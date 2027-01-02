# every vanilla Bedrock block texture, unmodified, from Mojang's official samples archive
import zipfile,re,sys
z=zipfile.ZipFile(sys.argv[1]);r='bedrock-samples-main/';o=zipfile.ZipFile(sys.argv[2],'w',zipfile.ZIP_DEFLATED,compresslevel=9);n=0
A={x.rsplit('.',1)[0] for x in z.namelist()}
for e in sorted(z.namelist()):
    k=e[len(r):]
    if k=='LICENSE.md' or k in('resource_pack/blocks.json','resource_pack/textures/terrain_texture.json') or re.match(r'resource_pack/textures/blocks/.*\.(png|tga)$',k) and not re.search(r'_(mers?|heightmap)\.(png|tga)$',k) and not(re.search(r'_normal\.\w+$',k) and re.sub(r'_normal\.\w+$','',e) in A):
        o.writestr(zipfile.ZipInfo(k,(2026,12,31,0,0,0)),z.read(e),zipfile.ZIP_DEFLATED);n+='blocks/' in k
o.close();print(n,'textures')
