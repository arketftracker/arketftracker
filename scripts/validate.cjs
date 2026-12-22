const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path')
process.chdir(path.join(__dirname,'..'))
const ajv=new (require('ajv'))({allErrors:true})
require('ajv-formats')(ajv)
const files=fs.readdirSync('data').filter(x=>x.endsWith('.json')),db={}
assert.equal(files.length,8)
const versions=new Set()
for(const file of files){
 const k=file.slice(0,-5),d=JSON.parse(fs.readFileSync('data/'+file))
 const valid=ajv.compile(JSON.parse(fs.readFileSync('schemas/'+k+'.schema.json')))
 assert(valid(d),k+JSON.stringify(valid.errors)?.slice(0,400))
 const rows=db[k]=d.records
 assert.equal(new Set(rows.map(x=>x.id)).size,rows.length)
 versions.add(d.version+d.verified)
 assert(!valid({...d,records:[{...rows[0],id:''}]}))
}
assert.equal(versions.size,1)
const sources=new Map(db['source-verification'].map(x=>[x.id,x.url]))
for(const rows of Object.values(db))for(const row of rows){
 if(row.sources)for(const s of row.sources)assert(sources.has(s))
 if(row.page)assert(row.sources.some(s=>sources.get(s)===row.page),row.id)
}
assert(db.faq.length > 0)
assert.equal(db['etf-coverage'].length,8)
assert.equal(db['etf-coverage'].filter(x=>x.combined&&x.trades).length,6)
console.log('8 schema checks and 8 negative tests passed. Source keys and canonical URLs matched.')
