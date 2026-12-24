// Node 18+. The game itself has no build-time dependency.
import {readFileSync as read, writeFileSync as write, mkdirSync as mkdir} from 'node:fs';
import {gzipSync, gunzipSync} from 'node:zlib';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const text=name=>read(name,'utf8');
const json=name=>JSON.parse(text(name));
const op=process.argv[2]||'build';
const tables=['lake','arches','relief','models'];
const entries={gold:'gold.rgbe',dusk:'dusk.rgbe',clear:'clear.rgbe',z0:'z0.raw',z1:'z1.raw',z2:'z2.raw',z3:'z3.raw',z4:'z4.raw',z5:'z5.raw',model:'models.bin'};
const prefix='// Scene metadata and gzip-compressed binary payloads. Use node bundle.mjs unpack to edit.\nconst SITE=';
if(op==='unpack'){
 const raw=text('resources.js').trimEnd();
 const pos=raw.indexOf(', PACK=');
 if(!raw.startsWith(prefix)||pos<0)throw Error('Invalid resource header');
 const site=JSON.parse(raw.slice(prefix.length,pos));
 const pack=JSON.parse(raw.slice(pos+7,-1));
 mkdir('assets',{recursive:true});
 for(const key of tables)write('assets/'+key+'.json',JSON.stringify(site[key],null,2)+'\n');
 for(const [key,path] of Object.entries(entries))write('assets/'+path,gunzipSync(Buffer.from(pack[key],'base64')));
 console.log('Wrote editable models, maps, RGBE skies and terrain to assets/');
}else if(op==='pack'){
 const site=Object.fromEntries(tables.map(k=>[k,json('assets/'+k+'.json')]));
 const pack={};
 for(const [key,name] of Object.entries(entries)){
  const data=read('assets/'+name);
  if(key[0]==='z'&&data.length!==site.relief[key[1]].r.length*site.relief[key[1]].n*2)throw Error(name+' has the wrong number of heights');
  if(name.endsWith('.rgbe')&&data.length!==1024*512*4)throw Error('Expected a 1024 x 512 RGBE sky');
  pack[key]=gzipSync(data,{level:7}).toString('base64');
 }
 write('resources.js',prefix+JSON.stringify(site)+', PACK='+JSON.stringify(pack)+';\n');
 write('lake.json',JSON.stringify(site.lake,null,2)+'\n');
 console.log('Updated resources.js and lake.json');
}else if(op==='build'){
 const image=f=>'data:image/jpeg;base64,'+read(f).toString('base64');
 const css=text('style.css').replace('url(summer-palace.jpg)',()=> 'url('+image('summer-palace.jpg')+')');
 const out=text('index.html').replace('<link rel="stylesheet" href="style.css">',()=>'<style>\n'+css+'</style>')
 .replace(/<script src="([\w.-]+\.js)"><\/script>/g,(_,f)=>{
   let src=text(f);
   if(f==='game.js')src=src.replace(/"([a-z-]+\.jpg)"/g,(_,path)=>JSON.stringify(image(path)));
   if(/<\/script/i.test(src))throw Error('Unexpected script terminator in '+f);
   return '<script>\n'+src+'\n</script>';
 });
 mkdir('dist',{recursive:true});
 write('dist/Beijing.html',out.replace('</body>',()=> '<!--\n'+text('LICENSE')+'-->\n</body>'));
 console.log('Open dist/Beijing.html in your browser');
}else throw Error('Usage: node bundle.mjs [build|unpack|pack]');
