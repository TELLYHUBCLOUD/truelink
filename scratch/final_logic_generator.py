import os
import re

# Domain lists from user request
shorteners_raw = """link4earn.in, bpshort.site, krownlinks.com, rayzershort.com, nxlink.in, shrinkme.me, toonhub4u.com, cashurl.win, autojankari.in, pdisk.pro, Linkcents.com, mazakisan.com, shrinkme.pro, me.ink, ngshortx.com, tvi.la, shrinkme.info, bgmiaimassist.in, earnbk.site, techymozo.com, fastnewz.xyz, publicearn.online, ckk.ai, shrinke.ink, link4earn.com, instantlinks.in, shrinkme.io, shortifyurl.in, sh-rt.link, Linkpays.in, shrinke.us, hubcdn.cloud, oko.sh, earnbylinks.xyz, linksxyz.in, earnpays.com, sorrylinks.com, yangoo.online, gyanilinks.com, SoftUrl.in, rskbros.com, pmikurl.online, galaxy-link.space, shortyfi.site, urltake.com, Nanolinks.in, olamovies.cam, privatemoviez.space, techyboy4u.com, examdegree.site, jiolink.net, Papajiurl.com, privatemoviez.cyou, v2links.in, olamovies.mom, sub2grow.com, clk.sh, flameurl.com, iir.ai, teraboxshrink.com, gbnow.xyz, shrinkme.vip, shortlinkverse.com, privatemoviez.website, redirly.icu, bdnewsx.com, shortpay.org, gplinks.pro, sdlinks.in, shrinkme.org, indianshortner.com, moonlinks.in, v2links.de, gameszone.one, teraboxshortlink.com, animedubhindi.com, trimlinkz.com, olamovies.watch, privatemoviez.autos, cryptobullo.com, Shortxlinks.com, linkbyte.in, modrefer.in, PapajiUrl.com, gameszone.ink, olamovies.beer, momolinks.in, vdrive.lol, myshrinker.com, vegafiles.pro, v2links.com, urlprofit.in, aceplux.xyz, swiftlnx.com, shrinkme.site, bitly.cx, iflylink.com, 7mb.io, privatemoviez.beer, tinylnk.me, earn2short.com, rinku.pro, engus.xyz, bindaaslinks.com, teralink.in, aipebel.com, odishayojana.com, earnshorts.com, linegee.net, toaplat.online, inddrive.com, notegopro.com, urlprime.com, shrinkme.top, archive.md, shrinkme.cc, tpshortlinks.site, vipcpm.in, links4u.shop, urlshortlink.top, linksense.in, narzolinks.click, cobralink.org, privatemoviez.boats, tei.ai, tii.la, apapajiurl.com, cloutgist.com, xdabo.com, rekogap.xyz, linkmint.in, linkshort.in, maalink.in, shrinkme.dev, linksflys.com, clickspay.in, linkshortify.com, unlocktoearn.com, anyshorturl.com, theglobaldiary.com, earn4link.in, genas.xyz, atglinks.com, sharedisklinks.com, pahe.plus, beetly.link, earnfly.net, dikriquotes.in, linkshortx.in, toonshub.xyz, shrtfly.com, psa.wf, gplinks.com, jansamparks.com, missioncareers.in, vgmlinks.click, vshort.xyz, lnk.ink, linksconsole.com, shopizo.fun, mplandrecord.info, linkify.ru, spoo.me, bicolink.com, aii.sh, ouo.press, ibit.ly, teraboxlinks.com, awaskit.in, urlshortx.io, enlink.in, mdiskshort.in, uii.io, pubnotepad.com, sub2go.net, nvlink.in, adsfly.in, mdiskshortner.link, trusturl.in, momolinks.site, traffic68.com, vegamoveis.link, followyou.me, ikiwiv.xyz, cashgrowth.online, sub2unlock.me, oii.la, urlspay.com, mvurl.site, urlshortx.com, ez4short.com, caslinks.com, vplinks.in, usanew.site, shortxlinks.xyz, hidden2history.in, teknoasian.com, shrinkearn.com, nsfer.xyz, kogap.xyz, tinyurl.com, shrinke.me, shrinkme.click, shrinkme.ink, kmhd.eu, lget2short.com, fly2url.com, cuttlinks.com, instantlinks.co, xtglinks.com, indiaearnx.in, welllinks.xyz, alpha-links.in, youlinks.in, luckyurl.in, is.gd, ouo.io, technicalatg.in, adrinolinks.in, RSlinks.net, up4cloud.com, shorturl.at, papajiurl.com, easysky.in, smallshorts.com, linkpays.in, just2earn.com, publicearn.net, yolo-school.com, sub2unlock.io, animekaizoku.xyz, powergam.online, krownlinks.me, lnbz.la, exe.io, sub4unlock.io, cutt.ly, sub4unlock.com, atozcartoonist.com, liteshort.com, minifyurls.in, exeygo.com, deadtoons.org, adrinolinks.com, nanolinks.in, hubcdn.fans, rempo.xyz, eu.org, linksgo.in, yorurl.com, nowshort.com, adurl.io, babylinks.in, hubcdn.org, cpmshort.com, 10drives.com, unblockedgames.world, linkjust.com, makelinks.in, softurl.in, shortxlinks.in, cuty.io, examzculture.in, arolinks.com, toonworld4all.me, urllinkshort.in, inshorturl.in, lksfy.com, MinifyUrls.in, xpshort.com, shortxlinks.com, get-to.link, tpi.li, indiaearnx.com, gplinks.co, vipshort.in, arlinks.in, vplink.in, vercel.app, droplink.co, get2short.com, go2.pics"""
filesharers_raw = """ZiddiFlix.com, wafflehacker.io, ziddiflix.com, terabox.link, 1gdflix.life, gdlink.dad, filepress.fun, filepress.cfd, filepress.shop, filepress.sbs, filepress.online, filepress.rest, filepress.boats, gdflix.dadfile, gdflix.das, filepress.lol, terabox.club, filepress.skin, live.click, filepress.icu, gdflix.rest, momerybox.com, hubcloud.club, driveserver.lol, hubcloud.vip, hubcloud.me, dad.file, hubcloud.work, filepress.ink, Ziddiflix.com, filepress.bond, filepress.top, filepress.click, filepress.store, filepress.dad, filebee.dad, gdflix.pro, gdflix.new, nexdrive.pro, hubcloud.day, gdflix.one, gdflix.top, hubcloud.tel, filepress.clik, gdflix.get, filepress.space, viralkhabarbull.com, filepress.live, gdlink.cfd, new6gdflix.dad, neodrive.cyou, gdflix.ink, mcloud.guru, dotflix.cfd, hianime.to, gdflix.com, gdflix.co, gcloud.cfd, teraboxlinke.com, ozolinks.art, gdflix.life, terabox.best, gdflix.icu, dldokan.fit, terabox.fun, dldokan.online, neodrive.click, gdflix.me, hubdrive.icu, ozolinks.xyz, messycloud.com, hubdrive.cloud, filepress.life, hubdrive.me, hubdrive.in, dldokan.com, new13gdflix.net, filebee.xyz, hubcloud.fo, hubcloud.lol, filepress.today, teraboxshare.com, hubdrive.wales, inventoryidea.com, toonrips.me, dotflix.lol, hubdrive.cc, gdflix.app, teraboxurl.com, teraboxlink.com, terasharelink.com, nephobox.com, terabox.com, terafileshare.com, hubdrive.life, xcloud.christmas, cinecloud.site, extralink.ink, hubdrive.my, cyberloom.best, gkyfilehost.shop, hubcloud.link, href.li, hubcloud.fyi, hubcloud.art, terasharefile.com, hubdrive.one, teraboxapp.com, hubcloud.in, linkvertise.com, gdshare.top, new7gdflix.net, terabox.app, transfer.it, gcloud.sbs, gdflix.dad, gdflix.cfd, gdflix.live, gdflix.cc, fastdlserver.life, av1core.com, filepress.wiki, xcloud.asia, filepress.cloud, gdflix.lol, drivehub.cfd, link-hub.net, direct-link.net, fastdlserver.site, hubcloud.one, freeterabox.com, fpgo.xyz, kmhd.eu, link-target.net, hubcloud.fit, hubcloud.dad, link-center.net, driveseed.org, 1024terabox.com, vfix.site, hubdrive.lat, hubcloud.foo, vcloud.zip, 1024tera.com, hubdrive.space, tmbcloud.online, google.com, gdflix.dev, gadgetsweb.xyz, gdflix.net"""
directlinks_raw = """dropbox.com, 1fichier.com, bzzhr.co, buzzheavier.com, streamtape.site, fuckingfast.net, yandex.ru, missav123.com, ozolinks.art, fastuplod.org, hidan.co, missav.ws, mydesi2.net, hianime.to, dropboxusercontent.com, pornhub.org, github.com, pornhub.com, streamtape.to, streamtape.cc, streamtape.com, linkh.at, 1337x.to, akirabox.com, tpxsub.com, pixeldrain.net, pixeldrain.com, eu.cc, streamtape.net, bbupload.to, supjav.com, sextb.net, pixeldrain.dev, fylio.com, inddrive.com, inddrive.in, mediafire.com, eporner.com, devuploads.com, vik1ngfile.site, dailymotion.com, vikingfile.com, erome.com, dupload.net, gofile.io, workers.dev"""
scrapers_raw = """1tamilmv.ms, letsupload.io, mediafire.com, skymovieshd.beer, 1tamilmv.esq, movies4u.rentals, 1tamilmv.moi, skymovieshd.pink, skymovieshd.blue, 1tamilmv.fi, 1tamilmv.soy, 1tamilmv.ist, 1tamilmv.kim, 1tamilmv.boo, 1tamilmv.pet, 1tamilmv.onl, skymovieshd.social, hblinks.pro, skymovieshd.land, movies4u.mba, 1tamilmv.tube, skymovieshd.credit, 1tamilmv.se, 1tamilmv.blue, cinematickit.org, 1tamilmv.vc, uhdmovies.tube, bollyflix.faith, 1tamilmv.dev, extraflix.cfd, 1tamilmv.gd, bollyflix.ist, movies4u.forex, 1cinevood.co, desiremovies.nagoya, xprime4u.live, vegamovies.gmbh, 1tamilmv.gy, 1tamilmv.cab, extraflix.ink, moviesmod.cafe, vegamovies.menu, movies4u.fund, skymovieshd.army, cinevood.legal, cinevood.onl, 1cinevood.business, 1tamilmv.dog, lustmaza.forum, bollyflix.vc, 1cinevood.agency, topmovies.pet, 1tamilmv.mba, bollyflix.esq, movies4u.care, movies4u.contact, extraflix.website, 1tamilmv.best, desiremovies.review, 1tamilmv.rest, lustmaza.casa, movies4u.rip, 1cinevood.boutique, bollyflix.vet, 1tamilmv.farm, desiremovies.party, uhdmovies.rip, katmoviehd.run, supplygang.site, katmoviehd.observer, moviesmod.plus, extraflix.fit, movies4u.nexus, lustmaza.work, world4ufree.bet, bollyflix.miami, katmoviehd.fans, hdhub4u.rehab, 1tamilmv.pink, uhdmovies.stream, savelinks.me, katmoviehd.pictures, 1tamilmv.kiwi, movies4u.fans, lustmaza.bond, 1cinevood.fyi, vegamovies.cricket, uhdmovies.earth, xprime4u.buzz, moviesmod.cards, 1tamilmv.lc, vegamovies.gt, cinefreak.ca, 1tamilmv.do, movies4u.army, nexdrive.rest, 1tamilmv.band, desiremovies.gripe, 1tamilmv.haus, 1cinevood.biz, lustmaza.surf, bollyflix.do, movies4u.health, moviesmod.build, privatemoviez.boats, xdmovies.site, uhdmovies.loan, bollyflix.sarl, desiremovies.gratis, modrefer.in, 1tamilmv.rsvp, donghuahindisub.in, vegamovies.gratis, movies4u.kitchen, movies4u.claims, 1tamilmv.earth, moviesmod.town, 1desiremovies.foo, bollyflix.supply, 1tamilmv.army, movielinkbd.pw, 1tamilmv.rodeo, nexdrive.you, xprime4u.one, moviesmod.pink, bollyflix.frl, 1tamilmv.immo, privatemoviez.fit, nexdrive.best, skymovieshd.movie, uhdmovies.ink, 1tamilmv.cymru, skymovieshd.you, 1tamilmv.gripe, moviesmod.blue, 1desiremovies.tel, nexdrive.blog, movies4u.style, nexdrive.dev, 1tamilmv.frl, xprime4u.click, 4khdhub.dad, privatemoviez.rest, mlsbd.co, leechpro.blog, bollyflix.moda, 4khdhub.fans, katmoviehd.cymru, movielinkbd.li, uhdmovies.pink, 1tamilmv.ltd, tollyflix.xyz, 4khdhub.click, sklinker.in, 1cinevood.watch, linkshub.fun, skymovieshd.fast, 1tamilmv.center, filecrypt.cc, world4ufree.tw, movies4u.promo, m4ulinks.com, katdrama.com, viewcrate.cc, skymovieshd.free, tollyflix.one, hdhub4u.limo, nexdrive.pro, fackyhindidonghuas.in, 4khdhub.link, katdrama.net, extraflix.mobi, toonworld4all.me, moviesmod.farm, modpro.blog, hblinks.org, 1tamilmv.gratis, xdmovies.wtf"""

def get_domains(raw):
    return sorted(list(set([d.strip().lower() for d in raw.split(",") if d.strip()])))

shorteners = get_domains(shorteners_raw)
filesharers = get_domains(filesharers_raw)
directlinks = get_domains(directlinks_raw)
scrapers = get_domains(scrapers_raw)

# Templates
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

# Logic Mapping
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
    # Shorteners
    'ouo': ('ouo', 'ouo_bypass'),
    'try2link': ('fz_engines', 'try2link_bypass'),
    'gyanilinks': ('fz_engines', 'gyanilinks_bypass'),
    'gtlinks': ('fz_engines', 'gyanilinks_bypass'),
    'gplinks': ('gplinks', 'gplinks_bypass'),
    # File Sharers
    'filepress': ('filesharers', 'filepress_bypass'),
    'pressbee': ('filesharers', 'filepress_bypass'),
    'gdtot': ('filesharers', 'gdtot_bypass'),
    'hubdrive': ('filesharers', 'drivescript_bypass'),
    'katdrive': ('filesharers', 'drivescript_bypass'),
    'drivefire': ('filesharers', 'drivescript_bypass'),
    # Direct Links
    'mediafire': ('directlinks', 'mediafire_bypass'),
    'yandex': ('directlinks', 'yandex_disk_bypass'),
    # Scrapers
    'cinevood': ('scrapers', 'cinevood_scrape'),
    'skymovieshd': ('scrapers', 'skymovieshd_scrape'),
    '1tamilmv': ('scrapers', 'tamilmv_scrape'),
}

def generate():
    all_categories = [
        (shorteners, 'shorteners'),
        (filesharers, 'filesharers'),
        (directlinks, 'directlinks'),
        (scrapers, 'scrapers')
    ]
    
    for domains, category in all_categories:
        for domain in domains:
            class_name = get_class_name(domain)
            content = None
            
            # Check transcript
            if category == 'shorteners':
                for k, v in FZ_TRANSCRIPT_MAP.items():
                    if domain.startswith(k) or k in domain:
                        content = TRANSCRIPT_TEMPLATE.format(
                            ClassName=class_name, domain=domain,
                            base_url=v['base_url'], ref_url=v['ref_url'], sltime=v['sltime']
                        )
                        break
            
            # Check engine
            if not content:
                for k, v in ENGINE_MAP.items():
                    if k in domain:
                        content = ENGINE_TEMPLATE.format(
                            ClassName=class_name, domain=domain,
                            module=v[0], func=v[1]
                        )
                        break
            
            if content:
                file_path = f"src/truelink/resolvers/{category}/{domain.replace('.', '_')}.py"
                with open(file_path, 'w') as f:
                    f.write(content)

generate()
print("Logic generation complete.")
