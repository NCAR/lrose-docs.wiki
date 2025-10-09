
import urllib.request
import re

# TODO: get list of all urls from lrose.net MediaWiki
url_list = ["http://wiki.lrose.net/index.php?title=Radx2Grid&action=edit"]

for url in url_list:
    f = urllib.request.urlopen(url)
    content = f.read()

    content_str = content.decode("utf-8")
      
    # cut & paste content is between </textarea> markers
    pattern = 'textarea'
    indexes = [m.start() for m in re.finditer(pattern, content_str)]

    if len(indexes) < 2:
        print("ERROR: textarea pattern not found ", url)
    else:
        md_content = content_str[indexes[0]+len(pattern):indexes[1]-2]
        # TODO: fix up any content that doesn't convert well, like the url links to lrose.net?
  
        m1 = re.search('title=', url) 
        m2 = re.search('&action', url) 
        out_file_name = url[m1.end():m2.start()]+'.mediawiki'
    
        with open(out_file_name, "w") as outfile:
            outfile.write(md_content)
    
