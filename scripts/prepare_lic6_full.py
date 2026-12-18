pbpaste > scripts/prepare_lic6_full.py
sed -i '' -E 's/\\([][_])/\1/g' scripts/prepare_lic6_full.py
python -m py_compile scripts/prepare_lic6_full.py && echo OK