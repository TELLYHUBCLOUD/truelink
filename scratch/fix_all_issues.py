"""Fix all issues in generated resolver files:
1. Class names starting with digits
2. Empty DOMAINS in pre-existing files  
3. Ensure all generated files have proper logic
"""

import os
import re

BASE = "src/truelink/resolvers"

def get_class_name(domain):
    """Generate valid Python class name from domain. Prefix 'Site' if starts with digit."""
    parts = re.split(r'[-.]', domain)
    name = "".join([p.capitalize() for p in parts])
    if name[0].isdigit():
        name = "Site" + name
    return name

# ====== FIX 1: Class names starting with digits ======

def fix_digit_class_names():
    """Fix class names starting with digits by prefixing 'Site'."""
    categories = ['shorteners', 'filesharers', 'directlinks', 'scrapers']
    fixed = 0
    for cat in categories:
        path = os.path.join(BASE, cat)
        files = [f for f in os.listdir(path) if f.endswith('.py') and f != '__init__.py']
        for f in files:
            fpath = os.path.join(path, f)
            with open(fpath, 'r') as fh:
                content = fh.read()
            
            # Find class names starting with digit
            matches = re.findall(r'class (\d\w+Resolver)', content)
            if matches:
                for old_name in matches:
                    new_name = "Site" + old_name
                    content = content.replace(f"class {old_name}", f"class {new_name}")
                with open(fpath, 'w') as fh:
                    fh.write(content)
                fixed += 1
    print(f"Fixed {fixed} files with digit-starting class names")

# ====== FIX 2: Pre-existing files with empty DOMAINS ======

# These are the original truelink resolvers that already have proper logic
# We should NOT overwrite them. Just need to make sure they're valid.

PRE_EXISTING_FILES = {
    'filesharers/buzzheavier.py',
    'filesharers/fichier.py', 
    'filesharers/filepress.py',
    'filesharers/gdtot.py',
    'filesharers/gofile.py',
    'filesharers/linkbox.py',
    'filesharers/lulacloud.py',
    'filesharers/mediafile.py',
    'filesharers/mediafire.py',
    'filesharers/onedrive.py',
    'filesharers/pcloud.py',
    'filesharers/pixeldrain.py',
    'filesharers/ranoz.py',
    'filesharers/swisstransfer.py',
    'filesharers/terabox.py',
    'filesharers/tmpsend.py',
    'filesharers/uploadee.py',
    'filesharers/yandexdisk.py',
    'directlinks/fuckingfast.py',
    'directlinks/spankbang.py',
    'directlinks/streamtape.py',
    'directlinks/xfeed.py',
    'directlinks/xham.py',
    'scrapers/cinevood.py',
    'scrapers/kayoanime.py',
    'shorteners/abstract_shortener.py',
    'shorteners/linkvertise.py',
    'shorteners/shareus_io.py',
}

# New files that were generated with names matching FZ transcript keys 
# but the domain didn't have ".in"/".com" etc in the key, so DOMAINS regex matched wrong

FZ_TRANSCRIPT_MAP = {
    'adrinolinks': {'base_url': 'https://adrinolinks.in', 'ref_url': 'https://bhojpuritop.in/', 'sltime': 8},
    'adsfly': {'base_url': 'https://go.adsfly.in/', 'ref_url': 'https://letest25.co/', 'sltime': 3},
    'anlinks': {'base_url': 'https://anlinks.in/', 'ref_url': 'https://dsblogs.fun/', 'sltime': 8},
    'ronylink': {'base_url': 'https://go.ronylink.com/', 'ref_url': 'https://livejankari.com/', 'sltime': 3},
    'evolinks': {'base_url': 'https://ads.evolinks.in/', 'ref_url': 'link', 'sltime': 3},
    'tnshort': {'base_url': 'https://news.sagenews.in/', 'ref_url': 'https://movies.djnonstopmusic.in/', 'sltime': 5},
    'xpshort': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'bdnewsx': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'techymozo': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'lolshort': {'base_url': 'https://get.lolshort.tech/', 'ref_url': 'https://tech.animezia.com/', 'sltime': 8},
    'onepagelink': {'base_url': 'https://go.onepagelink.in/', 'ref_url': 'https://gorating.in/', 'sltime': 3.1},
    'moneykamalo': {'base_url': 'https://go.moneykamalo.com/', 'ref_url': 'https://bloging.techkeshri.com/', 'sltime': 4},
    'droplink': {'base_url': 'https://droplink.co/', 'ref_url': 'https://yoshare.net/', 'sltime': 3.1},
    'tinyfy': {'base_url': 'https://tinyfy.in', 'ref_url': 'https://www.yotrickslog.tech/', 'sltime': 0},
    'krownlinks': {'base_url': 'https://go.hostadviser.net/', 'ref_url': 'blog.hostadviser.net/', 'sltime': 8},
    'du-link': {'base_url': 'https://du-link.in', 'ref_url': 'https://profitshort.com/', 'sltime': 0},
    'dulink': {'base_url': 'https://du-link.in', 'ref_url': 'https://profitshort.com/', 'sltime': 0},
    'indianshortner': {'base_url': 'https://indianshortner.com/', 'ref_url': 'https://moddingzone.in/', 'sltime': 5},
    'easysky': {'base_url': 'https://techy.veganab.co/', 'ref_url': 'https://camdigest.com/', 'sltime': 5},
    'tnlink': {'base_url': 'https://news.sagenews.in/', 'ref_url': 'https://knowstuff.in/', 'sltime': 5},
    'link4earn': {'base_url': 'https://link4earn.com', 'ref_url': 'https://studyis.xyz/', 'sltime': 6},
    'shortingly': {'base_url': 'https://go.blogytube.com/', 'ref_url': 'https://blogytube.com/', 'sltime': 5},
    'short2url': {'base_url': 'https://techyuth.xyz/blog', 'ref_url': 'https://blog.coin2pay.xyz/', 'sltime': 10},
    'urlsopen': {'base_url': 'https://s.humanssurvival.com/', 'ref_url': 'https://1topjob.xyz/', 'sltime': 5},
    'mdisk': {'base_url': 'https://mdisk.pro', 'ref_url': 'https://www.meclipstudy.in/', 'sltime': 5},
    'paisakamalo': {'base_url': 'https://go.paisakamalo.in', 'ref_url': 'https://healthtips.techkeshri.com/', 'sltime': 5},
    'linkpays': {'base_url': 'https://tech.smallinfo.in/Gadget/', 'ref_url': 'https://finance.filmypoints.in/', 'sltime': 6},
    'sklinks': {'base_url': 'https://sklinks.in', 'ref_url': 'https://dailynew.online/', 'sltime': 5},
    'link1s': {'base_url': 'https://link1s.com', 'ref_url': 'https://anhdep24.com/', 'sltime': 9},
    'tulinks': {'base_url': 'https://tulinks.one', 'ref_url': 'https://www.blogger.com/', 'sltime': 8},
    'vipurl': {'base_url': 'https://count.vipurl.in/', 'ref_url': 'https://kiss6kartu.in/', 'sltime': 5},
    'indyshare': {'base_url': 'https://indyshare.net', 'ref_url': 'https://insurancewolrd.in/', 'sltime': 3.1},
    'linkyearn': {'base_url': 'https://linkyearn.com', 'ref_url': 'https://gktech.uk/', 'sltime': 5},
    'earn4link': {'base_url': 'https://m.open2get.in/', 'ref_url': 'https://ezeviral.com/', 'sltime': 8},
    'linksly': {'base_url': 'https://go.linksly.co/', 'ref_url': 'https://en.themezon.net/', 'sltime': 5},
    'mdiskshortner': {'base_url': 'https://mdiskshortner.link', 'ref_url': 'https://yosite.net/', 'sltime': 0},
    'rocklinks': {'base_url': 'https://land.povathemes.com/', 'ref_url': 'https://blog.disheye.com/', 'sltime': 4.9},
    'mplaylink': {'base_url': 'https://tera-box.cloud/', 'ref_url': 'https://mvplaylink.in.net/', 'sltime': 5},
    'shrinke': {'base_url': 'https://en.shrinke.me/', 'ref_url': 'https://themezon.net/', 'sltime': 15},
    'urlspay': {'base_url': 'https://finance.smallinfo.in/', 'ref_url': 'https://tech.filmypoints.in/', 'sltime': 5},
    'tnvalue': {'base_url': 'https://page.finclub.in/', 'ref_url': 'https://finclub.in/', 'sltime': 8},
    'sxslink': {'base_url': 'https://getlink.sxslink.com/', 'ref_url': 'https://cinemapettai.in/', 'sltime': 5},
    'moneycase': {'base_url': 'https://last.moneycase.link/', 'ref_url': 'https://www.infokeeda.xyz/', 'sltime': 3.1},
    'urllinkshort': {'base_url': 'https://web.urllinkshort.in', 'ref_url': 'https://suntechu.in/', 'sltime': 5},
    'dtglinks': {'base_url': 'https://happyfiles.dtglinks.in/', 'ref_url': 'https://tech.filohappy.in/', 'sltime': 5},
    'v2links': {'base_url': 'https://vzu.us/', 'ref_url': 'https://newsbawa.com/', 'sltime': 5},
    'kpslink': {'base_url': 'https://kpslink.in/', 'ref_url': 'https://infotamizhan.xyz/', 'sltime': 3.1},
    'tamizhmasters': {'base_url': 'https://tamizhmasters.com/', 'ref_url': 'https://pokgames.com/', 'sltime': 5},
    'tglink': {'base_url': 'https://tglink.in/', 'ref_url': 'https://www.proappapk.com/', 'sltime': 5},
    'pandaznetwork': {'base_url': 'https://pandaznetwork.com/', 'ref_url': 'https://panda.freemodsapp.xyz/', 'sltime': 5},
    'url4earn': {'base_url': 'https://go.url4earn.in/', 'ref_url': 'https://techminde.com/', 'sltime': 8},
    'ez4short': {'base_url': 'https://ez4short.com/', 'ref_url': 'https://ez4mods.com/', 'sltime': 5},
    'dalink': {'base_url': 'https://get.tamilhit.tech/mr-x/tamil/', 'ref_url': 'https://www.tamilhit.tech/', 'sltime': 8},
    'omnifly': {'base_url': 'https://f.omnifly.in.net/', 'ref_url': 'https://ignitesmm.com/', 'sltime': 5},
    'sheralinks': {'base_url': 'https://sheralinks.com/', 'ref_url': 'https://blogyindia.com/', 'sltime': 0.8},
    'bindaaslinks': {'base_url': 'https://appsinsta.com/blog', 'ref_url': 'https://pracagov.com/', 'sltime': 3},
    'viplinks': {'base_url': 'https://m.vip-link.net/', 'ref_url': 'https://m.leadcricket.com/', 'sltime': 5},
    'shrinkforearn': {'base_url': 'https://shrinkforearn.in/', 'ref_url': 'https://wp.uploadfiles.in/', 'sltime': 8},
    'bringlifes': {'base_url': 'https://bringlifes.com/', 'ref_url': 'https://loanoffering.in/', 'sltime': 5},
    'linkfly': {'base_url': 'https://insurance.yosite.net/', 'ref_url': 'https://yosite.net/', 'sltime': 10},
    'earn2me': {'base_url': 'https://blog.filepresident.com/', 'ref_url': 'https://easyworldbusiness.com/', 'sltime': 5},
    'vplinks': {'base_url': 'https://vplink.in', 'ref_url': 'https://insurance.findgptprompts.com/', 'sltime': 5},
    'narzolinks': {'base_url': 'https://go.narzolinks.click/', 'ref_url': 'https://hydtech.in/', 'sltime': 5},
    'earn2short': {'base_url': 'https://go.earn2short.in/', 'ref_url': 'https://tech.insuranceinfos.in/', 'sltime': 0.8},
    'instantearn': {'base_url': 'https://get.instantearn.in/', 'ref_url': 'https://love.petrainer.in/', 'sltime': 5},
    'linkjust': {'base_url': 'https://linkjust.com/', 'ref_url': 'https://forexrw7.com/', 'sltime': 3.1},
    'pdiskshortener': {'base_url': 'https://pdiskshortener.com/', 'ref_url': '', 'sltime': 10},
    'publicearn': {'base_url': 'https://publicearn.com/', 'ref_url': 'https://careersides.com/', 'sltime': 4.9},
    'modijiurl': {'base_url': 'https://modijiurl.com/', 'ref_url': 'https://loanoffering.in/', 'sltime': 8},
    'linkshortx': {'base_url': 'https://linkshortx.in/', 'ref_url': 'https://nanotech.org.in/', 'sltime': 4.9},
    'shorito': {'base_url': 'https://go.shorito.com/', 'ref_url': 'https://healthgo.gorating.in/', 'sltime': 8},
    'pdisk': {'base_url': 'https://last.moneycase.link/', 'ref_url': 'https://www.webzeni.com/', 'sltime': 4.9},
    'ziplinker': {'base_url': 'https://ziplinker.net', 'ref_url': 'https://fintech.techweeky.com/', 'sltime': 1},
    'linkbnao': {'base_url': 'https://vip.linkbnao.com', 'ref_url': 'https://ffworld.xyz/', 'sltime': 2},
}

TRANSCRIPT_TEMPLATE = """from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.utils import transcript

class {ClassName}Resolver(BaseResolver):
    DOMAINS = ["{domain}"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await transcript(self.session, url, "{base_url}", "{ref_url}", {sltime})
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
"""

def fix_empty_domains_shorteners():
    """Fix shortener files that have empty DOMAINS by regenerating with transcript logic."""
    path = os.path.join(BASE, "shorteners")
    fixed = 0
    for f in os.listdir(path):
        if not f.endswith('.py') or f == '__init__.py':
            continue
        rel = f"shorteners/{f}"
        if rel in PRE_EXISTING_FILES:
            continue
        
        fpath = os.path.join(path, f)
        with open(fpath, 'r') as fh:
            content = fh.read()
        
        # Check for empty DOMAINS
        if 'DOMAINS = []' in content or ('DOMAINS' in content and re.search(r'DOMAINS = \[\s*\]', content)):
            # Extract domain from filename
            domain = f.replace('_', '.').replace('.py', '')
            
            # Find transcript mapping
            mapping = None
            for k, v in FZ_TRANSCRIPT_MAP.items():
                if k in domain or domain.startswith(k):
                    mapping = v
                    break
            
            if mapping:
                class_name = get_class_name(domain)
                new_content = TRANSCRIPT_TEMPLATE.format(
                    ClassName=class_name, domain=domain,
                    base_url=mapping['base_url'], ref_url=mapping['ref_url'],
                    sltime=mapping['sltime']
                )
                with open(fpath, 'w') as fh:
                    fh.write(new_content)
                fixed += 1
                print(f"  Fixed {rel} -> transcript({k})")
    
    print(f"Fixed {fixed} shortener files with empty DOMAINS")


# ====== FIX 3: Verify all engine files are syntactically valid ======

def verify_syntax():
    """Try to compile all generated Python files."""
    categories = ['shorteners', 'filesharers', 'directlinks', 'scrapers', 'engines']
    errors = 0
    for cat in categories:
        path = os.path.join(BASE, cat)
        if not os.path.exists(path):
            continue
        files = [f for f in os.listdir(path) if f.endswith('.py')]
        for f in files:
            fpath = os.path.join(path, f)
            try:
                with open(fpath, 'r') as fh:
                    compile(fh.read(), fpath, 'exec')
            except SyntaxError as e:
                print(f"  SYNTAX ERROR in {cat}/{f}: {e}")
                errors += 1
    print(f"Syntax errors found: {errors}")
    return errors


if __name__ == "__main__":
    print("=== Fixing digit-starting class names ===")
    fix_digit_class_names()
    
    print("\n=== Fixing empty DOMAINS in shorteners ===")
    fix_empty_domains_shorteners()
    
    print("\n=== Verifying syntax ===")
    verify_syntax()
