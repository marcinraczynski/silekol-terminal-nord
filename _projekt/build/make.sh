#!/bin/bash
# buduje prototyp: /home/user/work/out/silekol
set -e
W=/home/user/work; OUT=$W/out/silekol; T=wp-content/themes/TailBlade-WP
rm -rf $W/out && mkdir -p $W/out
cp -r $W/silekol $OUT
# nowe źródła stylów
cp $W/redesign-src/app.css $OUT/$T/src/styles/app.css
cp $W/redesign-src/css/*.css $OUT/$T/src/styles/css/
ln -sfn /home/user/tw/node_modules $OUT/$T/node_modules
cat > /home/user/tw/preview.css <<EOC
@import "$OUT/$T/src/styles/app.css";
@source "$OUT/**/*.html";
EOC
python3 $W/build/build.py $W/silekol $W/redesign-src $OUT
(cd /home/user/tw && npx @tailwindcss/cli -i preview.css -o $OUT/$T/src/styles/css/build-preview.css --minify 2>&1 | tail -1)
rm $OUT/$T/node_modules
