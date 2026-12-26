# id leaf width
case $1 in AU405) h=ia800101; p=/4/items;; gloria00prez) h=ia601907; p=/6/items;; losmuertosmandan00blas) h=ia802807; p=/21/items;; novelasexemplare00cerv) h=ia601809; p=/4/items;; escenasandaluzas00estb) h=ia600106; p=/14/items;; esac
curl -s -m 90 -o /tmp/lit/img/$1-$2.jpg -w "$1 $2 %{http_code} %{size_download}\n" "https://$h.us.archive.org/BookReader/BookReaderImages.php?id=$1&itemPath=$p/$1&server=$h.us.archive.org&page=n$2_w${3:-1000}.jpg"
