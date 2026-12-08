text = "café 🚀 東京"
print(len(text))                      # 9 code points
print(len(text.encode("utf-8")))      # 17 bytes
print(text.encode("utf-8"))
# b'caf\xc3\xa9 \xf0\x9f\x9a\x80 \xe6\x9d\xb1\xe4\xba\xac'
