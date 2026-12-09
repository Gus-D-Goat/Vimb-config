/* ─────────────────────────────────────────────────────────────
   vimb · user script (injected into every page at document end)

   Vimb has no Chrome/Firefox extension API. This script is the
   in-page layer: it stops clicks and scripted popups that point at
   well-known ad / redirect hosts. Network-level blocking belongs
   in DNS (AdGuard DNS, NextDNS) or a filtering proxy.

   Cosmetic ad hiding lives in the generated style.css.
   ───────────────────────────────────────────────────────────── */
(function () {
    'use strict';

    if (window.__vimbAdGuard) {
        return;
    }
    window.__vimbAdGuard = true;

    /* Well-known ad, tracker and redirect hosts. Plain hostnames only:
       legitimate shorteners (t.co, bit.ly) are deliberately not listed. */
    var BAD = /(^|\.)(doubleclick\.net|googlesyndication\.com|googleadservices\.com|adservice\.google\.[a-z.]+|amazon-adsystem\.com|adnxs\.com|rubiconproject\.com|pubmatic\.com|openx\.net|smartadserver\.com|adform\.net|criteo\.(com|net)|taboola\.com|outbrain\.com|revcontent\.com|zedo\.com|mgid\.com|popads\.net|propellerads\.com|adcash\.com|clickadu\.com|exoclick\.com|juicyads\.com|trafficjunky\.net|onclickads\.net|popcash\.net|hilltopads\.net|adsterra\.com)([:/]|$)/i;

    function badUrl(url) {
        return !!url && BAD.test(String(url));
    }

    /* Block clicks (and middle-clicks) on links that point at ad /
       redirect hosts. Capture phase: the page never sees the click. */
    function guardClick(event) {
        var target = event.target;
        var link = target && target.closest ? target.closest('a[href]') : null;
        if (link && badUrl(link.href)) {
            event.preventDefault();
            event.stopImmediatePropagation();
        }
    }
    document.addEventListener('click', guardClick, true);
    document.addEventListener('auxclick', guardClick, true);

    /* Only stop *scripted* popups to ad hosts. User-initiated popups
       (OAuth logins, "open in new tab" buttons) still work. */
    var rawOpen = window.open;
    window.open = function (url) {
        try {
            var active = navigator.userActivation && navigator.userActivation.isActive;
            if (!active && badUrl(url)) {
                return null;
            }
        } catch (err) {
            /* ignore */
        }
        return rawOpen.apply(window, arguments);
    };

    /* Remove meta-refresh redirects aimed at ad hosts. */
    function scrubMeta(root) {
        var metas;
        try {
            metas = root.querySelectorAll ? root.querySelectorAll('meta[http-equiv]') : [];
        } catch (err) {
            return;
        }
        for (var i = 0; i < metas.length; i++) {
            var meta = metas[i];
            var equiv = (meta.getAttribute('http-equiv') || '').toLowerCase();
            if (equiv === 'refresh' && badUrl(meta.getAttribute('content'))) {
                meta.remove();
            }
        }
    }
    scrubMeta(document);

    /* Catch redirect tags inserted after load. */
    try {
        new MutationObserver(function (mutations) {
            for (var i = 0; i < mutations.length; i++) {
                var added = mutations[i].addedNodes;
                for (var j = 0; j < added.length; j++) {
                    var node = added[j];
                    if (node.nodeType === 1) {
                        if (node.tagName === 'META') {
                            scrubMeta(node.parentNode || document);
                        } else {
                            scrubMeta(node);
                        }
                    }
                }
            }
        }).observe(document.documentElement, { childList: true, subtree: true });
    } catch (err) {
        /* MutationObserver unavailable: the static scrub still ran. */
    }
})();
