---
type: note
summary: Downloading authenticated sites, resuming cookies, and spidering URLs with wget.
---

# wget

Downloading websites and enumerating links with `wget`.

## Authenticated Downloads Using Cookies

```bash
# Authenticate and save session cookies
wget --keep-session-cookies --save-cookies cookies.txt --post-data 'username=<username>&password=<password>' http://<target>/path/to/login

# Download recursively using saved cookies
wget --load-cookies cookies.txt -r -p http://<target>/path/
```

```bash
# If cookie saving does not work, pass the Cookie header manually
wget --no-cookies --header "Cookie: <cookieid>=<cookie value>" -r -p http://<target>/path/
```

## Enumerate Known File Links Without Downloading

Loop over a list of domains and spider links:

```bash
for domain in $(cat domain-list.txt); do
  wget -r --no-parent --spider -U "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36 Edg/115.0.1901.183" "https://$domain" 2>&1 | tee "$domain.log"
done
```

Helper shell function for `~/.bashrc`:

```bash
function wgetspider {
  wget -r --no-parent --spider -U "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36 Edg/115.0.1901.183" "https://$1" 2>&1 | tee "$1.log"
}
```

Extract all URLs from the log:

```bash
grep '^--' "$1.log" | awk '{print $NF}' | sort -u > urls.txt
```
