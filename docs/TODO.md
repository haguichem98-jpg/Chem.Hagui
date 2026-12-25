# To do

Three things are still open.

## 1. Custom domain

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

## 2. FormSubmit alias

The contact form sends through FormSubmit. Until there is an alias, the
receiving address is written in `assets/js/main.js` (`FORMSUBMIT_ID`, at the
top of the contact form code), which anyone can read in the page's script.

1. FormSubmit gives an alias (a random string) after the form is activated:
   it is in the activation email, or ask FormSubmit for one.
2. Replace the address in `FORMSUBMIT_ID` with the alias, for example
   `const FORMSUBMIT_ID = "a1b2c3d4e5f6...";`.
3. Send a test message from the resume page to check it still arrives.

## 3. New CV PDF

`assets/Chem_Hagui_Resume_2026.pdf` still contains the phone number, the email
address and the old Amsterdam address. Replace it with the updated CV under the
same file name: every "Download CV" link points to that name.
