# TrueLink

[![PyPI version](https://img.shields.io/pypi/v/truelink.svg)](https://pypi.org/project/truelink/)
[![Downloads](https://static.pepy.tech/badge/truelink/month)](https://pepy.tech/project/truelink)

A Python library for resolving media URLs to direct download links from various file hosting services.

## Features

- **Asynchronous**: Built with `async/await` for efficient handling of multiple requests.
- **Easy to use**: Simple API with intuitive method names.
- **Categorized Resolvers**: Support for Shorteners, File Sharers, Direct Link Generators, and Site Scrapers.
- **Extensive Coverage**: Support for 600+ domains.
- **Caching**: Built-in caching for faster resolution of repeated requests.
- **Error handling**: Robust error handling for various edge cases.
- **Type-hinted**: Fully type-hinted codebase for better readability and maintainability.

## Installation

```bash
pip install truelink
```

## Quick Start

```python
import asyncio
from truelink import TrueLinkResolver

async def main():
    resolver = TrueLinkResolver()
    url = "https://gplinks.co/example"

    try:
        result = await resolver.resolve(url)
        print(f"Bypassed URL: {result.url}")
    except Exception as e:
        print(f"Error: {e}")

async def run():
    await main()

if __name__ == "__main__":
    asyncio.run(run())
```

## ☰ List Of Supported Sites

### » Shortener
link4earn.in, bpshort.site, krownlinks.com, rayzershort.com, nxlink.in, shrinkme.me, toonhub4u.com, cashurl.win, autojankari.in, pdisk.pro, Linkcents.com, mazakisan.com, shrinkme.pro, me.ink, ngshortx.com, tvi.la, shrinkme.info, bgmiaimassist.in, earnbk.site, techymozo.com, fastnewz.xyz, publicearn.online, ckk.ai, shrinke.ink, link4earn.com, instantlinks.in, shrinkme.io, shortifyurl.in, sh-rt.link, Linkpays.in, shrinke.us, hubcdn.cloud, oko.sh, earnbylinks.xyz, linksxyz.in, earnpays.com, sorrylinks.com, yangoo.online, gyanilinks.com, SoftUrl.in, rskbros.com, pmikurl.online, galaxy-link.space, shortyfi.site, urltake.com, Nanolinks.in, olamovies.cam, privatemoviez.space, techyboy4u.com, examdegree.site, jiolink.net, Papajiurl.com, privatemoviez.cyou, v2links.in, olamovies.mom, sub2grow.com, clk.sh, flameurl.com, iir.ai, teraboxshrink.com, gbnow.xyz, shrinkme.vip, shortlinkverse.com, privatemoviez.website, redirly.icu, bdnewsx.com, shortpay.org, gplinks.pro, sdlinks.in, shrinkme.org, indianshortner.com, moonlinks.in, v2links.de, gameszone.one, teraboxshortlink.com, animedubhindi.com, trimlinkz.com, olamovies.watch, privatemoviez.autos, cryptobullo.com, Shortxlinks.com, linkbyte.in, modrefer.in, PapajiUrl.com, gameszone.ink, olamovies.beer, momolinks.in, vdrive.lol, myshrinker.com, vegafiles.pro, v2links.com, urlprofit.in, aceplux.xyz, swiftlnx.com, shrinkme.site, bitly.cx, iflylink.com, 7mb.io, privatemoviez.beer, tinylnk.me, earn2short.com, rinku.pro, engus.xyz, bindaaslinks.com, teralink.in, aipebel.com, odishayojana.com, earnshorts.com, linegee.net, toaplat.online, inddrive.com, notegopro.com, urlprime.com, shrinkme.top, archive.md, shrinkme.cc, tpshortlinks.site, vipcpm.in, links4u.shop, urlshortlink.top, linksense.in, narzolinks.click, cobralink.org, privatemoviez.boats, tei.ai, tii.la, apapajiurl.com, cloutgist.com, xdabo.com, rekogap.xyz, linkmint.in, linkshort.in, maalink.in, shrinkme.dev, linksflys.com, clickspay.in, linkshortify.com, unlocktoearn.com, anyshorturl.com, theglobaldiary.com, earn4link.in, genas.xyz, atglinks.com, sharedisklinks.com, pahe.plus, beetly.link, earnfly.net, dikriquotes.in, linkshortx.in, toonshub.xyz, shrtfly.com, psa.wf, gplinks.com, jansamparks.com, missioncareers.in, vgmlinks.click, vshort.xyz, lnk.ink, linksconsole.com, shopizo.fun, mplandrecord.info, linkify.ru, spoo.me, bicolink.com, aii.sh, ouo.press, ibit.ly, teraboxlinks.com, awaskit.in, urlshortx.io, enlink.in, mdiskshort.in, uii.io, pubnotepad.com, sub2go.net, nvlink.in, adsfly.in, mdiskshortner.link, trusturl.in, momolinks.site, traffic68.com, vegamoveis.link, followyou.me, ikiwiv.xyz, cashgrowth.online, sub2unlock.me, oii.la, urlspay.com, mvurl.site, urlshortx.com, ez4short.com, caslinks.com, vplinks.in, usanew.site, shortxlinks.xyz, hidden2history.in, teknoasian.com, shrinkearn.com, nsfer.xyz, kogap.xyz, tinyurl.com, shrinke.me, shrinkme.click, shrinkme.ink, kmhd.eu, lget2short.com, fly2url.com, cuttlinks.com, instantlinks.co, xtglinks.com, indiaearnx.in, welllinks.xyz, alpha-links.in, youlinks.in, luckyurl.in, is.gd, ouo.io, technicalatg.in, adrinolinks.in, RSlinks.net, up4cloud.com, shorturl.at, papajiurl.com, easysky.in, smallshorts.com, linkpays.in, just2earn.com, publicearn.net, yolo-school.com, sub2unlock.io, animekaizoku.xyz, powergam.online, krownlinks.me, lnbz.la, exe.io, sub4unlock.io, cutt.ly, sub4unlock.com, atozcartoonist.com, liteshort.com, minifyurls.in, exeygo.com, deadtoons.org, adrinolinks.com, nanolinks.in, hubcdn.fans, rempo.xyz, eu.org, linksgo.in, yorurl.com, nowshort.com, adurl.io, babylinks.in, hubcdn.org, cpmshort.com, 10drives.com, unblockedgames.world, linkjust.com, makelinks.in, softurl.in, shortxlinks.in, cuty.io, examzculture.in, arolinks.com, toonworld4all.me, urllinkshort.in, inshorturl.in, lksfy.com, MinifyUrls.in, xpshort.com, shortxlinks.com, get-to.link, tpi.li, indiaearnx.com, gplinks.co, vipshort.in, arlinks.in, vplink.in, vercel.app, droplink.co, get2short.com, go2.pics

### » File Sharer
ZiddiFlix.com, wafflehacker.io, ziddiflix.com, terabox.link, 1gdflix.life, gdlink.dad, filepress.fun, filepress.cfd, filepress.shop, filepress.sbs, filepress.online, filepress.rest, filepress.boats, gdflix.dadfile, gdflix.das, filepress.lol, terabox.club, filepress.skin, live.click, filepress.icu, gdflix.rest, momerybox.com, hubcloud.club, driveserver.lol, hubcloud.vip, hubcloud.me, dad.file, hubcloud.work, filepress.ink, Ziddiflix.com, filepress.bond, filepress.top, filepress.click, filepress.store, filepress.dad, filebee.dad, gdflix.pro, gdflix.new, nexdrive.pro, hubcloud.day, gdflix.one, gdflix.top, hubcloud.tel, filepress.clik, gdflix.get, filepress.space, viralkhabarbull.com, filepress.live, gdlink.cfd, new6gdflix.dad, neodrive.cyou, gdflix.ink, mcloud.guru, dotflix.cfd, hianime.to, gdflix.com, gdflix.co, gcloud.cfd, teraboxlinke.com, ozolinks.art, gdflix.life, terabox.best, gdflix.icu, dldokan.fit, terabox.fun, dldokan.online, neodrive.click, gdflix.me, hubdrive.icu, ozolinks.xyz, messycloud.com, hubdrive.cloud, filepress.life, hubdrive.me, hubdrive.in, dldokan.com, new13gdflix.net, filebee.xyz, hubcloud.fo, hubcloud.lol, filepress.today, teraboxshare.com, hubdrive.wales, inventoryidea.com, toonrips.me, dotflix.lol, hubdrive.cc, gdflix.app, teraboxurl.com, teraboxlink.com, terasharelink.com, nephobox.com, terabox.com, terafileshare.com, hubdrive.life, xcloud.christmas, cinecloud.site, extralink.ink, hubdrive.my, cyberloom.best, gkyfilehost.shop, hubcloud.link, href.li, hubcloud.fyi, hubcloud.art, terasharefile.com, hubdrive.one, teraboxapp.com, hubcloud.in, linkvertise.com, gdshare.top, new7gdflix.net, terabox.app, transfer.it, gcloud.sbs, gdflix.dad, gdflix.cfd, gdflix.live, gdflix.cc, fastdlserver.life, av1core.com, filepress.wiki, xcloud.asia, filepress.cloud, gdflix.lol, drivehub.cfd, link-hub.net, direct-link.net, fastdlserver.site, hubcloud.one, freeterabox.com, fpgo.xyz, kmhd.eu, link-target.net, hubcloud.fit, hubcloud.dad, link-center.net, driveseed.org, 1024terabox.com, vfix.site, hubdrive.lat, hubcloud.foo, vcloud.zip, 1024tera.com, hubdrive.space, tmbcloud.online, google.com, gdflix.dev, gadgetsweb.xyz, gdflix.net

### » Direct Link Generator
dropbox.com, 1fichier.com, bzzhr.co, buzzheavier.com, streamtape.site, fuckingfast.net, yandex.ru, missav123.com, ozolinks.art, fastuplod.org, hidan.co, missav.ws, mydesi2.net, hianime.to, dropboxusercontent.com, pornhub.org, github.com, pornhub.com, streamtape.to, streamtape.cc, streamtape.com, linkh.at, 1337x.to, akirabox.com, tpxsub.com, pixeldrain.net, pixeldrain.com, eu.cc, streamtape.net, bbupload.to, supjav.com, sextb.net, pixeldrain.dev, fylio.com, inddrive.com, inddrive.in, mediafire.com, eporner.com, devuploads.com, vik1ngfile.site, dailymotion.com, vikingfile.com, erome.com, dupload.net, gofile.io, workers.dev

### » Site Scrapping
1tamilmv.ms, letsupload.io, mediafire.com, skymovieshd.beer, 1tamilmv.esq, movies4u.rentals, 1tamilmv.moi, skymovieshd.pink, skymovieshd.blue, 1tamilmv.fi, 1tamilmv.soy, 1tamilmv.ist, 1tamilmv.kim, 1tamilmv.boo, 1tamilmv.pet, 1tamilmv.onl, skymovieshd.social, hblinks.pro, skymovieshd.land, movies4u.mba, 1tamilmv.tube, skymovieshd.credit, 1tamilmv.se, 1tamilmv.blue, cinematickit.org, 1tamilmv.vc, uhdmovies.tube, bollyflix.faith, 1tamilmv.dev, extraflix.cfd, 1tamilmv.gd, bollyflix.ist, movies4u.forex, 1cinevood.co, desiremovies.nagoya, xprime4u.live, vegamovies.gmbh, 1tamilmv.gy, 1tamilmv.cab, extraflix.ink, moviesmod.cafe, vegamovies.menu, movies4u.fund, skymovieshd.army, cinevood.legal, cinevood.onl, 1cinevood.business, 1tamilmv.dog, lustmaza.forum, bollyflix.vc, 1cinevood.agency, topmovies.pet, 1tamilmv.mba, bollyflix.esq, movies4u.care, movies4u.contact, extraflix.website, 1tamilmv.best, desiremovies.review, 1tamilmv.rest, lustmaza.casa, movies4u.rip, 1cinevood.boutique, bollyflix.vet, 1tamilmv.farm, desiremovies.party, uhdmovies.rip, katmoviehd.run, supplygang.site, katmoviehd.observer, moviesmod.plus, extraflix.fit, movies4u.nexus, lustmaza.work, world4ufree.bet, bollyflix.miami, katmoviehd.fans, hdhub4u.rehab, 1tamilmv.pink, uhdmovies.stream, savelinks.me, katmoviehd.pictures, 1tamilmv.kiwi, movies4u.fans, lustmaza.bond, 1cinevood.fyi, vegamovies.cricket, uhdmovies.earth, xprime4u.buzz, moviesmod.cards, 1tamilmv.lc, vegamovies.gt, cinefreak.ca, 1tamilmv.do, movies4u.army, nexdrive.rest, 1tamilmv.band, desiremovies.gripe, 1tamilmv.haus, 1cinevood.biz, lustmaza.surf, bollyflix.do, movies4u.health, moviesmod.build, privatemoviez.boats, xdmovies.site, uhdmovies.loan, bollyflix.sarl, desiremovies.gratis, modrefer.in, 1tamilmv.rsvp, donghuahindisub.in, vegamovies.gratis, movies4u.kitchen, movies4u.claims, 1tamilmv.earth, moviesmod.town, 1desiremovies.foo, bollyflix.supply, 1tamilmv.army, movielinkbd.pw, 1tamilmv.rodeo, nexdrive.you, xprime4u.one, moviesmod.pink, bollyflix.frl, 1tamilmv.immo, privatemoviez.fit, nexdrive.best, skymovieshd.movie, uhdmovies.ink, 1tamilmv.cymru, skymovieshd.you, 1tamilmv.gripe, moviesmod.blue, 1desiremovies.tel, nexdrive.blog, movies4u.style, nexdrive.dev, 1tamilmv.frl, xprime4u.click, 4khdhub.dad, privatemoviez.rest, mlsbd.co, leechpro.blog, bollyflix.moda, 4khdhub.fans, katmoviehd.cymru, movielinkbd.li, uhdmovies.pink, 1tamilmv.ltd, tollyflix.xyz, 4khdhub.click, sklinker.in, 1cinevood.watch, linkshub.fun, skymovieshd.fast, 1tamilmv.center, filecrypt.cc, world4ufree.tw, movies4u.promo, m4ulinks.com, katdrama.com, viewcrate.cc, skymovieshd.free, tollyflix.one, hdhub4u.limo, nexdrive.pro, fackyhindidonghuas.in, 4khdhub.link, katdrama.net, extraflix.mobi, toonworld4all.me, moviesmod.farm, modpro.blog, hblinks.org, 1tamilmv.gratis, xdmovies.wtf
