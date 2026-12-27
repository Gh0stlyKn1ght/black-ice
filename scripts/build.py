from pathlib import Path
import json,subprocess as sp,re,shutil,sys
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
D=json.loads((R/'manifests/design.json').read_text())
def out(p,s):
 p.parent.mkdir(exist_ok=True,parents=True);p.write_text(s+'\n')
def font(f,alt):
 return f if f.lower() in sp.getoutput('fc-list : family').lower() else alt
mono=font('JetBrainsMono Nerd Font','Fira Code')
tech=font('Iosevka','Fira Code')
meter=font('IBM Plex Mono','DejaVu Sans Mono')
def colors(k,accent=''):
 t=dict(zip(D['roles'].split(),['#'+x for x in D[k].split()]))
 if accent:t['accent']=accent
 return t
def build(k,accent='',suffix=''):
 t=colors(k,accent);a,b,g,c,f,s=[t[x] for x in 'accent gunmetal graphite carbon white steel'.split()]
 n='BI-'+k+suffix
 P=R/'themes/gtk'/n
 css=(R/'themes/gtk/base.css').read_text().splitlines()
 css.insert(1,'\n'.join('@define-color '+x+' '+y+';' for x,y in t.items()))
 if k=='purple-tokyo-bloom':
  css.append('.xfce4-panel.background, .xfce4-panel button {color:#E5BAFF;background:#170B20;} .xfce4-panel button:checked, .xfce4-panel button:checked label {background:#CF84FF;color:#160B20;border-radius:5px;} #XfcePanelWindowWrapper, #panel-81.background {border:2px solid #BD79E0;border-radius:11px;}')
 if k=='wangan-sunset':
  css.append('.xfce4-panel.background, .xfce4-panel button {background:#1A0C24;color:#FFB38A;} .xfce4-panel button:checked {background:#643346;color:#FFCC66;border-radius:5px;} entry:focus {border-color:#FFB38A;}')
 if k=='folio':
  css.append('.xfce4-panel.background, .xfce4-panel button {background:#090909; color:#E9E6DB; font-family:"Fira Code",monospace; font-size:9pt; box-shadow:none;} .xfce4-panel button:checked {background:#E9E6DB; color:#090909;} .xfce4-panel button:checked label {color:#090909;} button,entry,headerbar {border-radius:0;}')
 for v in (3,4):
  if v==4:css[0]=css[0].replace('Adwaita/gtk-contained-dark','Default/Default-dark')
  for name in ['gtk','gtk-dark']:out(P/f'gtk-{v}.0/{name}.css','\n'.join(css))
 out(R/f'themes/notifications/{n}/xfce-notify-4.0/gtk.css',f'#XfceNotifyWindow {{background:{b};color:{f};border:1px solid {g};border-left:3px solid {a};padding:12px;}} #XfceNotifyWindow label {{color:{f};}}')
 W=R/'themes/xfwm4'/n/'xfwm4'
 out(W/'themerc',f'active_text_color={f}\ninactive_text_color={s}\nbutton_spacing=0\nbutton_offset=2\nshow_app_icon=true\nfull_width_title=true\ntitle_shadow_active=false\ntitle_shadow_inactive=false\nshadow_opacity=18')
 for state in ['active','inactive','prelight','pressed']:
  bg=b if state=='inactive' else g
  ink={'active':f,'inactive':s,'prelight':a,'pressed':c}[state]
  if state in ('active','inactive'):
   for piece in ['title-'+str(i) for i in range(1,6)]+['top-left','top-right','left','right','bottom','bottom-left','bottom-right']:
    size=(4,28) if piece.startswith(('title','top')) else (2,2)
    im=Image.new('RGB',size,bg if size[1]==28 else t['border'])
    if state=='active' and size[1]==28:ImageDraw.Draw(im).line((0,0,4,0),a)
    im.save(W/f'{piece}-{state}.png')
  for button in ['close','maximize','hide','menu','stick','shade']:
   im=Image.new('RGB',(24,28),a if state=='pressed' else bg);dr=ImageDraw.Draw(im)
   if state!='inactive':dr.line((0,0,24,0),a)
   if button=='close':
    x=t['red'] if state=='prelight' else ink
    for y,z in [(10,18),(18,10)]:dr.line((8,y,16,z),x,2)
   elif button=='maximize':dr.rectangle((7,10,16,18),outline=ink)
   elif button=='stick':dr.ellipse((9,11,15,17),outline=ink)
   else:
    for y in ([11,14,17] if button=='menu' else [11] if button=='shade' else [17]):dr.line((7,y,16,y),ink,2)
   im.save(W/f'{button}-{state}.png')
   if button in ('maximize','stick','shade'):
    dr.line((9,14,14,14),ink);im.save(W/f'{button}-toggled-{state}.png')
 I=R/'assets/icons'/n
 out(I/'index.theme',f'[Icon Theme]\nName=Black Ice · {D["names"][k]}\nInherits=Flat-Remix-Blue-Dark,Adwaita,hicolor\nDirectories=scalable\n\n[scalable]\nSize=24\nType=Scalable\nMinSize=12\nMaxSize=512')
 for line in (R/'assets/icons/grid').read_text().splitlines():
  names,path=line.split('|')
  for name in names.split():
   stroke=a if name in ['blackice','start-here','folder','user-home','xfce4-whiskermenu','system-file-manager','inode-directory'] or name.startswith('folder-') else f
   out(I/f'scalable/{name}.svg',f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><path d="{path}" fill="none" stroke="{stroke}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/></svg>')
 cur=R/'assets/cursors'/n
 out(cur/'index.theme','[Icon Theme]\nName='+n+'-cursor\nInherits=Adwaita')
 lines=[]
 for size in (24,32,48,64):
  im=Image.new('RGBA',(size*4,size*4));dr=ImageDraw.Draw(im);u=size/6
  dr.polygon([(int(x*u),int(y*u)) for x,y in [(2,1),(2,19),(7,15),(11,23),(15,21),(11,13),(19,13)]],fill=a,outline=c,width=int(u))
  im.resize((size,size),Image.Resampling.LANCZOS).save(cur/f'{size}.png')
  lines.append(f'{size} {size//12} {size//24} {size}.png')
 out(cur/'cursor.conf','\n'.join(lines));(cur/'cursors').mkdir(exist_ok=True)
 sp.run(['xcursorgen','cursor.conf','cursors/left_ptr'],cwd=cur,check=True)
 for alias in ['default','arrow']:shutil.copy(cur/'cursors/left_ptr',cur/'cursors'/alias)
 ansi=[g,t['red'],t['green'],t['amber'],'#87AAEF',t['violet'],a,f,s,'#FF8291','#ABE9BD','#FFD18A','#A9C7FF','#C8B7FA',a,'#FFFFFF']
 scheme=f'[Scheme]\nName={n}\nColorUseTheme=FALSE\nColorBackground={c}\nColorForeground={f}\nColorCursor={a}\nColorSelection={g}\nColorPalette='+(';'.join(ansi))
 out(R/f'themes/terminal/{n}.theme',scheme)
 q=f'[General]\nDescription={n}\nBlur=false\nOpacity=1.0\n'
 for key,color in [('Background',c),('Foreground',f)]+[('Color'+str(i),x) for i,x in enumerate(ansi[:8])]:
  for end,col in [('',color),('Intense',ansi[int(key[-1])+8] if key.startswith('Color') else color)]:
   q+=f'\n[{key}{end}]\nColor='+','.join(map(str,bytes.fromhex(col[1:])))+'\n'
 out(R/f'themes/terminal/{n}.colorscheme',q)
 out(R/f'themes/rofi/{n}.rasi',f'''* {{ background-color: transparent; text-color: {f}; font: "{tech} 11"; }}
window {{ width: 560px; background-color: {b}; border: 1px; border-color: {a}; padding: 16px; }}
inputbar {{ padding: 8px; background-color: {g}; spacing: 8px; }}
listview {{ lines: 9; margin: 8px 0px 0px; }}
element {{ padding: 8px; }}
element selected {{ background-color: {g}; text-color: {a}; }}
element-text {{ text-color: inherit; }}''')
 out(R/f'config/tmux/{n}.conf',f'''set -g status-style "bg={b},fg={f}"
set -g status-left "#[fg={a},bold] #S  "
set -g status-right "#[fg={s}]%a %d  #[fg={a}]%H:%M "
set -g window-status-current-style "fg={c},bg={a}"
set -g pane-border-style "fg={g}"
set -g pane-active-border-style "fg={a}"
set -g mode-style "fg={c},bg={a}"
bind -n M-Left select-pane -L
bind -n M-Right select-pane -R
bind -n M-Up select-pane -U
bind -n M-Down select-pane -D
bind v split-window -h
bind s choose-tree -s''')
 styles={'text':(f,c),'selection':(c,a),'cursor':(a,None),'line-numbers':(s,b),'current-line':(None,g),'def:comment':(s,None),'def:keyword':(t['violet'],None),'def:string':(t['green'],None),'def:decimal':(t['amber'],None),'def:function':(a,None)}
 xml=f'<style-scheme id="{n}" name="{D["names"][k]}" version="1.0">\n'
 for label,(fg,bg) in styles.items():xml+=f'<style name="{label}"'+(f' foreground="{fg}"' if fg else '')+(f' background="{bg}"' if bg else '')+'/>\n'
 out(R/f'config/editors/{n}.xml',xml+'</style-scheme>')
 vs={'name':D['names'][k],'type':'dark','colors':{'editor.background':c,'editor.foreground':f,'editorCursor.foreground':a,'editor.selectionBackground':t['raised'],'sideBar.background':b,'activityBar.background':g,'statusBar.background':b,'focusBorder':a,'terminal.background':c,'terminal.foreground':f},'tokenColors':[{'scope':scope,'settings':{'foreground':col}} for scope,col in zip(['keyword','string','comment','constant.numeric','entity.name.function'],[t['violet'],t['green'],s,t['amber'],a])]}
 out(R/f'config/editors/vscode/{n}.json',json.dumps(vs,indent=2))
 out(R/f'config/editors/{n}.vim','set background=dark\n'+''.join(f'hi {x} guifg={y} guibg={c}\n' for x,y in [('Normal',f),('String',t['green']),('Keyword',t['violet']),('Comment',s),('Function',a),('Number',t['amber']),('LineNr',s),('Statement',t['violet']),('Identifier',f),('Type',a),('Special',t['amber']),('Operator',s)]))
 with (R/f'config/editors/{n}.vim').open('a') as stream:
  stream.write(f'hi StatusLine gui=bold guifg={c} guibg={a}\nhi CursorLine guibg={g}\n')
 from finish import finish
 finish(R,n,t)
 return n
if __name__=='__main__':
 for k in D['names']:build(k)
 out(R/'config/editors/vscode/package.json',json.dumps(dict(name='black-ice-colors',displayName='Black Ice',publisher='local',version='1.0.0',engines={'vscode':'^1.80.0'},categories=['Themes'],contributes={'themes':[{'label':v,'uiTheme':'vs-dark','path':f'./BI-{k}.json'} for k,v in D['names'].items()]}),indent=2))
