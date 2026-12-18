# To do

## Point the site at its final address

The site's full address is written in the page headers (canonical, `og:url`,
`og:image`, hreflang), in `sitemap.xml`, `robots.txt` and `tools/build_fr.py`.
One command changes all of them:

1. From the repository root, run the script with the new address:

   ```bash
   python3 tools/set_domain.py https://example.com
   ```

2. The script rewrites the address in those files, writes `CNAME` with the host
   (for example `example.com`) and rebuilds the French pages. For a
   `*.github.io` address it removes `CNAME` instead, because GitHub Pages
   doesn't need one there.
3. Check the changes, then commit and push them.
4. For a custom domain: on GitHub open **Settings → Pages**, enter the same
   domain under "Custom domain", and add the DNS records GitHub lists there at
   your domain provider.

Running the script again with the same address changes nothing. To go back,
run it with the old address, for example
`python3 tools/set_domain.py https://haguichem98-jpg.github.io/Chem.Hagui`.

Note: search engines only read `robots.txt` at the root of a host. At
`https://haguichem98-jpg.github.io/Chem.Hagui/` it sits in a subfolder and is
ignored. It starts working once the site has its own domain. The sitemap can
still be submitted by hand in Google Search Console.
