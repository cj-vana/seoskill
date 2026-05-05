# Core Web Vitals Guidance Reference

## Use when
Use this when evaluating image, script, layout, rendering, Lighthouse, CrUX, Search Console page experience, or other performance evidence.

## Inputs
- Field evidence such as CrUX, Search Console Core Web Vitals, RUM, or analytics reports.
- Lab evidence such as Lighthouse, Unlighthouse, WebPageTest, or local browser traces.
- Repo inventory for framework, route templates, images, scripts, and package scripts.
- Rendered page observations when available.

## Checks
- Separate field data from lab diagnostics; field data reflects real users, lab data helps diagnose likely causes.
- For LCP, inspect hero image/text, server response, render-blocking CSS/JS, font loading, preloads, image sizing, and lazy loading above the fold.
- For INP, inspect heavy client scripts, hydration, third-party widgets, event handlers, long tasks, and route-level JavaScript bundles.
- For CLS, inspect image/video dimensions, ad/embed slots, font swaps, late banners, cookie notices, and dynamic content insertion.
- Map findings to likely templates/routes before recommending implementation work.
- Inspect likely repository implementation targets for each metric before proposing fixes.
- Note device, connection, geography, page group, and sample-size limits when provided.
- Use Lighthouse findings as candidates for validation, not as field-impact proof.

## Implementation targets

| Metric | Likely files or components to inspect | Typical checks |
| --- | --- | --- |
| LCP | Route page templates, root/app layouts, hero components, image components, font loading, global CSS, server/data loaders, metadata/preload helpers, CDN/image config | Hero asset dimensions and priority, above-fold lazy loading, render-blocking CSS/JS, server latency, font display, preconnect/preload candidates. |
| INP | Client components, hydration boundaries, event handlers, analytics/tag-manager loaders, third-party widgets, package/build config, large shared components | Long tasks, excessive JavaScript, delayed hydration, heavy listeners, unnecessary client rendering, third-party script scheduling. |
| CLS | Layout templates, image/video/embed components, ad slots, cookie/banner components, font CSS, dynamic content modules, global CSS | Missing dimensions, late inserted UI, reserved space for embeds/ads, font swap behavior, animation/layout shifts. |
| TTFB-supporting context | Server routes, middleware, data fetching, caching config, API calls, edge/serverless settings | Cache misses, blocking data requests, redirects, middleware overhead, slow origin or SSR work. |

## Output fields
- `metric`
- `evidence_type`
- `url_or_route`
- `affected_template`
- `observed_value`
- `likely_cause`
- `confidence`
- `recommended_action`
- `verification`

## Do not
- Do not claim Core Web Vitals improved without field or repeatable lab verification.
- Do not apply generic performance advice without identifying the metric and route/template affected.
- Do not treat one Lighthouse run as production-wide proof.
- Do not run browser, crawl, or external lab tooling without user approval.
