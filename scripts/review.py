#!/usr/bin/env python3
"""Package a production review. Local files only. No render or approval action."""
import argparse
import base64
import hashlib
import json
import math
import sys
import wave
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA = {'.jpg':'image/jpeg', '.jpeg':'image/jpeg', '.png':'image/png',
         '.webp':'image/webp', '.svg':'image/svg+xml', '.mp3':'audio/mpeg',
         '.wav':'audio/wav', '.m4a':'audio/mp4', '.ogg':'audio/ogg',
         '.pcm':'audio/wav'}

def required(row, fields):
    if not isinstance(row, dict):
        raise ValueError("每个条目应是一个对象")
    for k in fields.split():
        if not isinstance(row.get(k), str) or not row[k].strip():
            raise ValueError("缺少文本字段 " + k)

def make(path):
    path = path.resolve(strict=True)
    doc = json.loads(path.read_text(encoding='utf-8-sig'))
    required(doc, "title version audience value format")
    assets, needs = {}, []
    def link(row, key, label, kind):
        if not row.get(key):
            if label:
                needs.append(label)
            return
        ref=Path(row[key])
        if ref.is_absolute():
            raise ValueError("素材请用相对路径")
        asset=(path.parent/ref).resolve(strict=True)
        if not asset.is_relative_to(path.parent):
            raise ValueError("素材必须放在清单所在目录或其子目录内")
        mime=MEDIA.get(asset.suffix.lower(), '')
        if not asset.is_file() or not mime.startswith(kind + '/') or not asset.stat().st_size:
            raise ValueError("不支持或空白的素材 " + asset.name)
        raw=asset.read_bytes()
        if asset.suffix.lower()=='.pcm':
            if row.get('encoding')!='s16le-48000-mono' or len(raw)%2:
                raise ValueError("裸 PCM 仅支持明确标注的 48 kHz 单声道 s16le")
            blob=BytesIO()
            with wave.open(blob,'wb') as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(48000)
                f.writeframes(raw)
            raw=blob.getvalue()
        idx=hashlib.sha256(raw).hexdigest()
        assets[idx]='data:'+mime+';base64,'+base64.b64encode(raw).decode('ascii')
        row[key]=idx

    link(doc,'logo',None,'image')
    if not isinstance(doc.get('roles'),list) or not isinstance(doc.get('shots'),list) or not doc['shots']:
        raise ValueError("需要 roles 列表及至少一个镜头")
    if not doc['roles'] and not doc.get('silent'):
        needs.append('确认是否无声，或补发声者')
    names=set()
    for r in doc['roles']:
        required(r,'name look')
        name=r['name']
        if name in names:
            raise ValueError("重复角色 "+name)
        names.add(name)
        link(r,'image',None if r.get('offscreen') else name+'的定妆图','image')
        r.setdefault('voices',[])
        choices=set()
        if (r.get('mute') or doc.get('silent')) and r['voices']:
            raise ValueError("无声设定与候选配音矛盾 "+name)
        if not (r.get('mute') or doc.get('silent')) and not r['voices']:
            needs.append(name+'的试听')
        for v in r['voices']:
            required(v,'id label text')
            if v['id'] in choices:
                raise ValueError("同一角色的候选编号重复 "+name)
            choices.add(v['id'])
            link(v,'audio',name+' '+v['id']+' 的试听','audio')
        if r.get('pick') and r['pick'] not in choices:
            raise ValueError("预选音色不在候选中 "+name)
    ids=set()
    end=0
    for s in doc['shots']:
        required(s,'id chapter title action')
        if s['id'] in ids:
            raise ValueError("重复镜号 "+s['id'])
        ids.add(s['id'])
        a,b=s['start'],s['end']
        if not all(type(t) in (int,float) and math.isfinite(t) for t in (a,b)) or a<end or b<=a:
            raise ValueError("时码重叠或倒置 "+s['id'])
        if a-end>.01:
            needs.append(s['id']+' 前的时间空档')
        end=b
        if not isinstance(s.get('lines'),list):
            raise ValueError("台词需使用列表，空镜用 []")
        for line in s['lines']:
            if not isinstance(line,list) or len(line)!=2 or not all(isinstance(v,str) and v.strip() for v in line):
                raise ValueError("每句需写 [说话者, 台词] "+s['id'])
            name=line[0]
            unambiguous = name=='旁白' and sum(n.endswith('旁白') for n in names)==1
            if name not in names and not unambiguous and name not in ['屏幕','字幕','屏幕字','音效'] and not any(
                    name==n+mode for n in names for mode in ['心声','字幕','口型','旁白']):
                needs.append('核对发声者 '+name)
        link(s,'image',None if s.get('reuse') else s['id']+' 的关键帧','image')
    for shot in doc['shots']:
        if shot.get('reuse') and not shot.get('image'):
            origin=next((v for v in doc['shots'] if v['id']==shot['reuse'] and v.get('image')),None)
            if origin is None:
                raise ValueError("找不到复用的画面 "+shot['id'])
            shot['image']=origin['image']
    doc['needs']=list(dict.fromkeys(needs))
    doc['stamp']=hashlib.sha256(json.dumps(doc,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:12]
    doc['assets']=assets
    return doc

def build(doc, target):
    if target.is_symlink():
        raise ValueError('输出路径不能是符号链接')
    if target.suffix.lower()!='.html':
        raise ValueError("审阅页请用 .html")
    raw=json.dumps(doc,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    page=(ROOT/'assets'/'review.html').read_text(encoding='utf-8')
    if page.count('@@PROJECT@@')!=1:
        raise ValueError('缺少审阅模板')
    target.parent.mkdir(parents=True,exist_ok=True)
    license_text=(ROOT/'LICENSE').read_text(encoding='utf-8')
    page=page.replace('</body>', '<!--\n'+license_text+'-->\n</body>', 1)
    target.write_text(page.replace('@@PROJECT@@',raw),encoding='utf-8')

def inspect(doc, feedback):
    # Report choices, not authority. Any subsequent production request must come from the user.
    if feedback.get('stamp')!=doc['stamp']:
        raise ValueError('意见来自别的版本，先按镜号比对，不能直接套用')
    allowed={r['name']:{v['id'] for v in r['voices']} for r in doc['roles']}
    for k,v in feedback.get('choices',{}).items():
        if k not in allowed or v not in allowed[k]:
            raise ValueError('意见含未知角色或选声 '+k)
    lines={s['id']+' / '+str(j):pair for s in doc['shots']
           for j,pair in enumerate(s['lines'],1)}
    for key,change in feedback.get('edits',{}).items():
        if (key not in lines or not isinstance(change,dict) or
            [change.get('role'),change.get('origin')]!=lines[key] or
            not isinstance(change.get('text'),str)):
            raise ValueError('改词的镜号、角色或原句不匹配 '+key)
    print(json.dumps({k:feedback.get(k) for k in ('choices','edits','notes','checked')},ensure_ascii=False,indent=2))
    print('这是审阅记录。请对照用户本轮回复确认制作范围。')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path)
    parser.add_argument('-o','--output',type=Path)
    parser.add_argument('--feedback',type=Path)
    args=parser.parse_args()
    doc=make(args.manifest)
    print(doc['title'],doc['version'],doc['stamp'],len(doc['shots']),'镜',doc['shots'][-1]['end'],'秒')
    print('待补 '+ '、'.join(doc['needs']) if doc['needs'] else '素材引用齐全。需另核实内容和用户确认。')
    if args.feedback:
        inspect(doc,json.loads(args.feedback.read_text(encoding='utf-8-sig')))
    if args.output:
        if args.output.resolve()==args.manifest.resolve() or (
                args.feedback and args.output.resolve()==args.feedback.resolve()):
            raise ValueError('不能覆盖清单或意见文件')
        build(doc,args.output)
        print(args.output.resolve())

if __name__=='__main__':
    try:
        main()
    except (ValueError,KeyError,TypeError,OSError,AttributeError) as e:
        sys.exit("审阅资料错误："+str(e))
