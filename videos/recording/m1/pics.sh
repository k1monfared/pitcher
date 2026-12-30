P=/Users/k1/public/patreon-posts/photos
while read n a b c; do k=1; for i in $a $b $c; do scp -q k76:patreon-media/stills/$n-$i.png $P/$n-photo$k.png; k=$((k+1)); done; done
