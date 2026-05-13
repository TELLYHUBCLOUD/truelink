import os
import re

# Domain lists from user request
shorteners_raw = """link4earn.in, bpshort.site, krownlinks.com, rayzershort.com, nxlink.in, shrinkme.me, toonhub4u.com, cashurl.win, autojankari.in, pdisk.pro, Linkcents.com, mazakisan.com, shrinkme.pro, me.ink, ngshortx.com, tvi.la, shrinkme.info, bgmiaimassist.in, earnbk.site, techymozo.com, fastnewz.xyz, publicearn.online, ckk.ai, shrinke.ink, link4earn.com, instantlinks.in, shrinkme.io, shortifyurl.in, sh-rt.link, Linkpays.in, shrinke.us, hubcdn.cloud, oko.sh, earnbylinks.xyz, linksxyz.in, earnpays.com, sorrylinks.com, yangoo.online, gyanilinks.com, SoftUrl.in, rskbros.com, pmikurl.online, galaxy-link.space, shortyfi.site, urltake.com, Nanolinks.in, olamovies.cam, privatemoviez.space, techyboy4u.com, examdegree.site, jiolink.net, Papajiurl.com, privatemoviez.cyou, v2links.in, olamovies.mom, sub2grow.com, clk.sh, flameurl.com, iir.ai, teraboxshrink.com, gbnow.xyz, shrinkme.vip, shortlinkverse.com, privatemoviez.website, redirly.icu, bdnewsx.com, shortpay.org, gplinks.pro, sdlinks.in, shrinkme.org, indianshortner.com, moonlinks.in, v2links.de, gameszone.one, teraboxshortlink.com, animedubhindi.com, trimlinkz.com, olamovies.watch, privatemoviez.autos, cryptobullo.com, Shortxlinks.com, linkbyte.in, modrefer.in, PapajiUrl.com, gameszone.ink, olamovies.beer, momolinks.in, vdrive.lol, myshrinker.com, vegafiles.pro, v2links.com, urlprofit.in, aceplux.xyz, swiftlnx.com, shrinkme.site, bitly.cx, iflylink.com, 7mb.io, privatemoviez.beer, tinylnk.me, earn2short.com, rinku.pro, engus.xyz, bindaaslinks.com, teralink.in, aipebel.com, odishayojana.com, earnshorts.com, linegee.net, toaplat.online, inddrive.com, notegopro.com, urlprime.com, shrinkme.top, archive.md, shrinkme.cc, tpshortlinks.site, vipcpm.in, links4u.shop, urlshortlink.top, linksense.in, narzolinks.click, cobralink.org, privatemoviez.boats, tei.ai, tii.la, apapajiurl.com, cloutgist.com, xdabo.com, rekogap.xyz, linkmint.in, linkshort.in, maalink.in, shrinkme.dev, linksflys.com, clickspay.in, linkshortify.com, unlocktoearn.com, anyshorturl.com, theglobaldiary.com, earn4link.in, genas.xyz, atglinks.com, sharedisklinks.com, pahe.plus, beetly.link, earnfly.net, dikriquotes.in, linkshortx.in, toonshub.xyz, shrtfly.com, psa.wf, gplinks.com, jansamparks.com, missioncareers.in, vgmlinks.click, vshort.xyz, lnk.ink, linksconsole.com, shopizo.fun, mplandrecord.info, linkify.ru, spoo.me, bicolink.com, aii.sh, ouo.press, ibit.ly, teraboxlinks.com, awaskit.in, urlshortx.io, enlink.in, mdiskshort.in, uii.io, pubnotepad.com, sub2go.net, nvlink.in, adsfly.in, mdiskshortner.link, trusturl.in, momolinks.site, traffic68.com, vegamoveis.link, followyou.me, ikiwiv.xyz, cashgrowth.online, sub2unlock.me, oii.la, urlspay.com, mvurl.site, urlshortx.com, ez4short.com, caslinks.com, vplinks.in, usanew.site, shortxlinks.xyz, hidden2history.in, teknoasian.com, shrinkearn.com, nsfer.xyz, kogap.xyz, tinyurl.com, shrinke.me, shrinkme.click, shrinkme.ink, kmhd.eu, lget2short.com, fly2url.com, cuttlinks.com, instantlinks.co, xtglinks.com, indiaearnx.in, welllinks.xyz, alpha-links.in, youlinks.in, luckyurl.in, is.gd, ouo.io, technicalatg.in, adrinolinks.in, RSlinks.net, up4cloud.com, shorturl.at, papajiurl.com, easysky.in, smallshorts.com, linkpays.in, just2earn.com, publicearn.net, yolo-school.com, sub2unlock.io, animekaizoku.xyz, powergam.online, krownlinks.me, lnbz.la, exe.io, sub4unlock.io, cutt.ly, sub4unlock.com, atozcartoonist.com, liteshort.com, minifyurls.in, exeygo.com, deadtoons.org, adrinolinks.com, nanolinks.in, hubcdn.fans, rempo.xyz, eu.org, linksgo.in, yorurl.com, nowshort.com, adurl.io, babylinks.in, hubcdn.org, cpmshort.com, 10drives.com, unblockedgames.world, linkjust.com, makelinks.in, softurl.in, shortxlinks.in, cuty.io, examzculture.in, arolinks.com, toonworld4all.me, urllinkshort.in, inshorturl.in, lksfy.com, MinifyUrls.in, xpshort.com, shortxlinks.com, get-to.link, tpi.li, indiaearnx.com, gplinks.co, vipshort.in, arlinks.in, vplink.in, vercel.app, droplink.co, get2short.com, go2.pics"""

def get_domains(raw):
    return sorted(list(set([d.strip().lower() for d in raw.split(",") if d.strip()])))

shorteners = get_domains(shorteners_raw)

# Mappings from FZ checker (re-using previous dict)
FZ_TRANSCRIPT_MAP = {
    'adrinolinks': {'base_url': 'https://adrinolinks.in', 'ref_url': 'https://bhojpuritop.in/', 'sltime': 8},
    'adsfly': {'base_url': 'https://go.adsfly.in/', 'ref_url': 'https://letest25.co/', 'sltime': 3},
    'anlinks': {'base_url': 'https://anlinks.in/', 'ref_url': 'https://dsblogs.fun/', 'sltime': 8},
    'ronylink': {'base_url': 'https://go.ronylink.com/', 'ref_url': 'https://livejankari.com/', 'sltime': 3},
    'evolinks': {'base_url': 'https://ads.evolinks.in/', 'ref_url': 'link', 'sltime': 3},
    'tnshort': {'base_url': 'https://news.sagenews.in/', 'ref_url': 'https://movies.djnonstopmusic.in/', 'sltime': 5},
    'xpshort': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'push.bdnewsx': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'techymozo': {'base_url': 'https://xpshort.com/', 'ref_url': 'https://www.comptegratuite.com/', 'sltime': 4.9},
    'go.lolshort': {'base_url': 'https://get.lolshort.tech/', 'ref_url': 'https://tech.animezia.com/', 'sltime': 8},
    'onepagelink': {'base_url': 'https://go.onepagelink.in/', 'ref_url': 'https://gorating.in/', 'sltime': 3.1},
    'earn.moneykamalo': {'base_url': 'https://go.moneykamalo.com/', 'ref_url': 'https://bloging.techkeshri.com/', 'sltime': 4},
    'droplink': {'base_url': 'https://droplink.co/', 'ref_url': 'https://yoshare.net/', 'sltime': 3.1},
    'tinyfy': {'base_url': 'https://tinyfy.in', 'ref_url': 'https://www.yotrickslog.tech/', 'sltime': 0},
    'krownlinks': {'base_url': 'https://go.hostadviser.net/', 'ref_url': 'blog.hostadviser.net/', 'sltime': 8},
    'du-link': {'base_url': 'https://du-link.in', 'ref_url': 'https://profitshort.com/', 'sltime': 0},
    'dulink': {'base_url': 'https://du-link.in', 'ref_url': 'https://profitshort.com/', 'sltime': 0},
    'indianshortner': {'base_url': 'https://indianshortner.com/', 'ref_url': 'https://moddingzone.in/', 'sltime': 5},
    'm.easysky': {'base_url': 'https://techy.veganab.co/', 'ref_url': 'https://camdigest.com/', 'sltime': 5},
    'tnlink': {'base_url': 'https://news.sagenews.in/', 'ref_url': 'https://knowstuff.in/', 'sltime': 5},
    'link4earn': {'base_url': 'https://link4earn.com', 'ref_url': 'https://studyis.xyz/', 'sltime': 6},
    'shortingly': {'base_url': 'https://go.blogytube.com/', 'ref_url': 'https://blogytube.com/', 'sltime': 5},
    'short2url': {'base_url': 'https://techyuth.xyz/blog', 'ref_url': 'https://blog.coin2pay.xyz/', 'sltime': 10},
    'urlsopen': {'base_url': 'https://s.humanssurvival.com/', 'ref_url': 'https://1topjob.xyz/', 'sltime': 5},
    'mdisk': {'base_url': 'https://mdisk.pro', 'ref_url': 'https://www.meclipstudy.in/', 'sltime': 5},
    'pkin': {'base_url': 'https://go.paisakamalo.in', 'ref_url': 'https://healthtips.techkeshri.com/', 'sltime': 5},
    'go.paisakamalo': {'base_url': 'https://go.paisakamalo.in', 'ref_url': 'https://healthtips.techkeshri.com/', 'sltime': 5},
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
    'v2.kpslink': {'base_url': 'https://v2.kpslink.in/', 'ref_url': 'https://infotamizhan.xyz/', 'sltime': 5},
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
}

ENGINE_MAP = {
    'ouo': ('ouo', 'ouo_bypass'),
    'try2link': ('fz_engines', 'try2link_bypass'),
    'gyanilinks': ('fz_engines', 'gyanilinks_bypass'),
    'gtlinks': ('fz_engines', 'gyanilinks_bypass'),
    'gplinks': ('gplinks', 'gplinks_bypass'),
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

ENGINE_TEMPLATE = """from __future__ import annotations
from truelink.resolvers.base import BaseResolver
from truelink.types import LinkResult
from truelink.resolvers.engines.{module} import {func}

class {ClassName}Resolver(BaseResolver):
    DOMAINS = ["{domain}"]
    async def resolve(self, url: str) -> LinkResult:
        bypassed_url = await {func}(self.session, url)
        filename, size, mime_type = await self._fetch_file_details(bypassed_url)
        return LinkResult(url=bypassed_url, filename=filename, size=size, mime_type=mime_type)
"""

def get_class_name(domain):
    return "".join([part.capitalize() for part in re.split(r'[-.]', domain)])

def generate():
    for domain in shorteners:
        class_name = get_class_name(domain)
        mapping = None
        
        # Check for transcript mapping
        for k, v in FZ_TRANSCRIPT_MAP.items():
            if domain.startswith(k) or k in domain:
                mapping = v
                break
        
        if mapping:
            content = TRANSCRIPT_TEMPLATE.format(
                ClassName=class_name,
                domain=domain,
                base_url=mapping['base_url'],
                ref_url=mapping['ref_url'],
                sltime=mapping['sltime']
            )
        else:
            # Check for engine mapping
            engine = None
            for k, v in ENGINE_MAP.items():
                if k in domain:
                    engine = v
                    break
            
            if engine:
                content = ENGINE_TEMPLATE.format(
                    ClassName=class_name,
                    domain=domain,
                    module=engine[0],
                    func=engine[1]
                )
            else:
                # Keep generic for now if no match
                continue
        
        file_path = f"src/truelink/resolvers/shorteners/{domain.replace('.', '_')}.py"
        with open(file_path, 'w') as f:
            f.write(content)

generate()
