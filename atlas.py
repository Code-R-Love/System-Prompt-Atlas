#!/usr/bin/env python3
"""Dependency-free archive CLI. Never executes prompt or supporting source files."""
from __future__ import annotations
import argparse
import difflib
import json
from pathlib import Path
import sys
from atlaslib import ROOT, build_index, catalog_files, load_index, resolve, safe_archive_path, search, select

def positive(value):
    value=int(value)
    if value<1 or value>100000: raise argparse.ArgumentTypeError('Use a number from 1 to 100000.')
    return value

def main(argv=None, root=ROOT):
    parser=argparse.ArgumentParser(description='System Prompt Atlas — browse, search, compare, and verify a pinned source archive.')
    commands=parser.add_subparsers(dest='command',required=True)
    for name in ('list','search','export'):
        p=commands.add_parser(name)
        if name=='search': p.add_argument('query');p.add_argument('--content',action='store_true',help='Search actual text as well as metadata')
        p.add_argument('--provider');p.add_argument('--kind');p.add_argument('--collection');p.add_argument('--provenance',choices=('community-capture','project-published'));p.add_argument('--unique',action='store_true',help='Keep one artifact per identical byte sequence')
        if name!='export':p.add_argument('--limit',type=positive,default=30);p.add_argument('--json',action='store_true')
        else:p.add_argument('--format',choices=('json','jsonl','csv'),default='jsonl');p.add_argument('--output',type=Path,required=True);p.add_argument('--with-text',action='store_true');p.add_argument('--overwrite',action='store_true')
    p=commands.add_parser('show');p.add_argument('artifact');p.add_argument('--source',action='store_true',help='Print metadata instead of file contents')
    p=commands.add_parser('compare');p.add_argument('before');p.add_argument('after');p.add_argument('--context',type=int,default=3);p.add_argument('--stat',action='store_true')
    p=commands.add_parser('stats');p.add_argument('--json',action='store_true')
    p=commands.add_parser('verify');p.add_argument('--json',action='store_true')
    p=commands.add_parser('duplicates');p.add_argument('--limit',type=positive,default=10);p.add_argument('--json',action='store_true')
    args=parser.parse_args(argv)
    try:
        index=load_index(root)
        if args.command in ('list','search','export'):
            options={k:getattr(args,k) for k in ('provider','kind','unique','collection','provenance')}
            entries=search(index,args.query,content=args.content,root=root,**options) if args.command=='search' else select(index,**options)
            if args.command=='export':
                target=args.output.resolve()
                # Never overwrite tracked project files or archive data through export.
                if target.is_relative_to(root.resolve()) and not target.is_relative_to((root/'exports').resolve()): raise ValueError('Exports inside this checkout must go in exports/.')
                if target.exists() and not args.overwrite: raise ValueError('Output already exists. Choose another file or use --overwrite.')
                rows=[]
                for e in entries:
                    row=dict(e)
                    if args.with_text:row['content']=safe_archive_path(root,e['path']).read_text(encoding='utf-8') if e['text'] else None
                    rows.append(row)
                target.parent.mkdir(parents=True,exist_ok=True)
                if args.format=='json':text=json.dumps({'schemaVersion':index['schemaVersion'],'source':index['source'],'sources':index.get('sources',[]),'entries':rows},ensure_ascii=False,indent=2)+'\n'
                elif args.format=='jsonl':text=''.join(json.dumps(row,ensure_ascii=False)+'\n' for row in rows)
                else:
                    import csv,io
                    stream=io.StringIO(newline='');fields=list(rows[0]) if rows else ['id','path'];writer=csv.DictWriter(stream,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows);text=stream.getvalue()
                target.write_text(text,encoding='utf-8',newline='\n');print(f'Exported {len(rows)} artifacts to {target}')
            elif args.json:print(json.dumps({'total':len(entries),'shown':min(len(entries),args.limit),'entries':entries[:args.limit]},ensure_ascii=False,indent=2))
            else:
                for e in entries[:args.limit]: print(f"{e['id']}  {e['provider']:<11} {e['kind']:<20} {e['path']}")
                print(f'{min(len(entries),args.limit)} shown / {len(entries)} matching artifacts')
        elif args.command=='show':
            e=resolve(index,args.artifact)
            if args.source: print(json.dumps(e,ensure_ascii=False,indent=2))
            elif not e['text']:raise ValueError('Binary asset: use --source for metadata or open the file directly.')
            else:sys.stdout.write(safe_archive_path(root,e['path']).read_text(encoding='utf-8'))
        elif args.command=='compare':
            if args.context<0 or args.context>100: raise ValueError('Context must be from 0 to 100 lines.')
            a,b=resolve(index,args.before),resolve(index,args.after)
            if not a['text'] or not b['text']:raise ValueError('Compare requires two text artifacts.')
            before=safe_archive_path(root,a['path']).read_text(encoding='utf-8').splitlines();after=safe_archive_path(root,b['path']).read_text(encoding='utf-8').splitlines()
            if len(before)*len(after)>20_000_000:raise ValueError('Comparison exceeds 20,000,000 line pairs. Export and use a larger-file diff tool.')
            differences=list(difflib.unified_diff(before,after,fromfile=a['path'],tofile=b['path'],n=args.context,lineterm=''))
            if args.stat:
                added=sum(line.startswith('+') and not line.startswith('+++') for line in differences);removed=sum(line.startswith('-') and not line.startswith('---') for line in differences)
                print(json.dumps({'before':a['id'],'after':b['id'],'addedLines':added,'removedLines':removed,'identical':a['sha256']==b['sha256']},indent=2))
            else: print('\n'.join(differences) if differences else 'Identical text.')
        elif args.command=='stats':
            if args.json: print(json.dumps(index['stats'],indent=2))
            else:
                s=index['stats'];print(f"{s['artifacts']:,} artifacts | {s['providers']} provider groups | {s['uniqueBlobs']:,} distinct file contents")
                for provider,count in s['byProvider'].items(): print(f'{provider:<14} {count:>5,}')
                print(f"Source: {index['source']['repository']} @ {index['source']['commit']}")
        elif args.command=='duplicates':
            groups=index['duplicates'][:args.limit]
            if args.json:print(json.dumps({'totalGroups':len(index['duplicates']),'groups':groups},indent=2))
            else:
                for group in groups:
                    print(group['sha256'])
                    for identity in group['ids']:print('  '+resolve(index,identity)['path'])
                print(f'{len(groups)} shown / {len(index["duplicates"])} duplicate groups')
        elif args.command=='verify':
            rebuilt=build_index(root)
            if rebuilt!=index:raise ValueError('Index does not match archive. Run scripts/build_catalog.py and review the changes.')
            for name,text in catalog_files(rebuilt).items():
                if (root/'catalog'/name).read_text(encoding='utf-8')!=text:raise ValueError(f'Generated catalog differs: {name}')
            result={'verified':True,'artifacts':len(index['entries']),'sourceCommit':index['source']['commit'],'sourceCommits':{s['id']:s['commit'] for s in index.get('sources',[])},'note':'Source identity and catalog consistency checked. Provider authenticity is not established.'}
            print(json.dumps(result,indent=2) if args.json else f"Verified {result['artifacts']:,} source blobs and all generated catalog files. This does not authenticate provider claims.")
        return 0
    except (ValueError,OSError,KeyError,TypeError,json.JSONDecodeError) as error:
        print(f'Atlas: {error}',file=sys.stderr);return 2

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
