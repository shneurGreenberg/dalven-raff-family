#!/usr/bin/env python3
"""Export JSON/CSV + local public document previews from a checked-out Sites Worker.
Run: python export_snapshot.py site-source/worker/index.js research CHECKPOINT.json
No network, no execution of embedded site JavaScript, no R2 or guest data access.
"""
import argparse, ast, base64, csv, html, json, re
from pathlib import Path

def main():
 p=argparse.ArgumentParser();p.add_argument('worker',type=Path);p.add_argument('destination',type=Path);p.add_argument('checkpoint',type=Path);a=p.parse_args();dest=a.destination;dest.mkdir(parents=True,exist_ok=True)
 s=a.worker.read_text(encoding='utf-8');prefix='const html=';assert s.startswith(prefix),'Unsupported source layout: inspect newest Worker before extraction';h,end=json.JSONDecoder().raw_decode(s[len(prefix):]);
 def get(name):
  t='const '+name+'=';return json.JSONDecoder().raw_decode(h[h.index(t)+len(t):].lstrip())[0]
 def dump(name,v):
  (dest/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 lookup=get('lookup');english=get('english');parents=get('parents');possible=get('ties32');docs=get('docs23');candidate=get('historicalCandidates37');assets=get('visualAssets32');portraits=get('archivedPortraits');
 people=[]
 for id,f in lookup.items():
  people.append(dict(id=id,profile_url='https://family-album-dg-six.drawnbroth24.chatgpt.site/#p-'+id,name_he=f[0],name_en=english.get(f[0],f[0]),subtitle_he=f[1],subtitle_en=english.get(f[1],f[1]),aliases=f[2],story_he=f[3],branch=f[4],source_summary=f[5],open_question=f[6],raw_lookup_fields=f))
 # First 11 locations are JS arrays of literals; parse only those literals, never execute page code.
 b=re.search(r'const stops\s*=\s*(\[.*?\]);\s*stops\.push\((.*?)\);\s*const extra29=',h,re.S);assert b,'Base location structure changed';base=ast.literal_eval(b.group(1));base+=list(ast.literal_eval('['+b.group(2)+']'));loc=base+get('extra29');locations=[dict(index=i,longitude=x[0],latitude=x[1],name_he=x[2],name_en=x[3],date_label=x[4],people=x[5].split(),note_he=x[6],note_en=x[7],extra_fields=x[8:]) for i,x in enumerate(loc)]
 def clean(x):return html.unescape(re.sub(r'<[^>]+>','',x)).strip().rstrip('←').strip()
 time= re.search(r'<section[^>]*id="time".*?</section>',h,re.S).group(0);timeline=[]
 for m in re.finditer(r'<a[^>]*href="(#.*?)"[^>]*class="event"[^>]*>\s*<time>(.*?)</time><span><b>(.*?)</b>(.*?)</span></a>',time,re.S):
  link,date,title,body=m.groups();timeline.append(dict(profile_or_view=link[1:],date_he=clean(date),date_en=english.get(clean(date),clean(date)),title_he=clean(title),title_en=english.get(clean(title),clean(title)),description_he=clean(body),description_en=english.get(clean(body),clean(body))))
 def dyn(f):
  year,k,th,te,bh,be,before=f;timeline.append(dict(profile_or_view='p-'+k,date_he=year,date_en=year,title_he=th,title_en=te,description_he=bh,description_en=be,original_insert_before=before))
 for m in re.finditer(r"\nnewEvent33\((.*?)\);",h):dyn(ast.literal_eval('['+m.group(1)+']'))
 ex=re.search(r'for\(const \[year,k,h,e,u,v,before\] of (\[.*?\])\)\{\s*let aa=node',h,re.S);assert ex
 for x in ast.literal_eval(ex.group(1)):dyn(x)
 def chronology(e):
  t=e['date_he'];special={'תש״ל':19700000,'תשד״מ בקירוב':19840000,'תשס״ב':20020000,'תשע״ז':20170000,'כסלו תשפ״ז':20261200,'דצמבר 2026':20261201};y=re.search(r'(?:17|18|19|20)\d{2}',t);d=re.match(r'(\d{1,2})\.(\d{1,2})\.(?:17|18|19|20)\d{2}',t);return special.get(t,int(y[0])*10000+(int(d[2])*100+int(d[1]) if d else 0) if y else 99999999)
 timeline.sort(key=chronology)
 previews=dest/'document-previews';previews.mkdir(exist_ok=True);vis=[]
 for x in assets:
  x=dict(x);uri=x.pop('image');fmt,data=uri.split(',',1);ext={'data:image/webp;base64':'webp','data:image/png;base64':'png','data:image/jpeg;base64':'jpg'}[fmt];name=x['id']+'.'+ext;assert re.fullmatch(r'[A-Za-z0-9_-]+\.(?:webp|png|jpg)',name);(previews/name).write_bytes(base64.b64decode(data));x['preview_path']='research/document-previews/'+name;vis.append(x)
 # Portrait references refer to payloads already embedded in worker/index.js; the asset metadata retains attribution.
 dump('people.json',people);dump('parents.json',parents);dump('possible-ties.json',possible);dump('historical-candidates.json',candidate);dump('research-journal.json',docs);dump('locations.json',locations);dump('timeline.json',timeline);dump('visual-sources.json',vis);dump('portrait-references.json',portraits)
 rows=[]
 for typ,items in [('journal',docs),('possible-tie',possible),('visual',vis)]:
  for x in items:
   title=x.get('title',x.get('he','')[:100]);conf=x.get('confidence31',x.get('confidence',''));links=x.get('sources',x.get('matches',[]));
   for link in links:rows.append([typ,x.get('num',x.get('id','')),title,' '.join(x.get('profiles',[])),link,str(conf)])
 with (dest/'source-links.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.writer(f);w.writerow(['type','id_or_batch','title','profile_ids','source_url','confidence']);w.writerows(rows)
 cp=json.loads(a.checkpoint.read_text());assert len(people)==cp['counts']['people'] and len(docs)==cp['counts']['journal_records'] and len(locations)==cp['counts']['map_stops'] and len(vis)==cp['counts']['document_previews'];assert len(timeline)==cp['counts']['timeline_events'],f'events {len(timeline)} != {cp["counts"]["timeline_events"]}'
 snapshot=dict(checkpoint=cp,people=people,parents=parents,possible_ties=possible,historical_candidates=candidate,research_journal=docs,locations=locations,timeline=timeline,visual_sources=vis,portrait_references=portraits,notes='Research snapshot of public-facing source data; no guest submissions or private system credentials. Parent graph is accepted links, some from family testimony; confidence is in journal. Use current live Sites source for edits and deployment, not this snapshot alone.')
 # Small standalone research snapshot has no base64 images or Worker runtime.
 (dest.parent/'Dalven-Raff-Research-Snapshot.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('Exported:',len(people),'people;',len(docs),'journal;',len(possible),'possible ties;',len(locations),'locations;',len(timeline),'events;',len(vis),'document previews; sources',len(rows))
if __name__=='__main__':main()
