from PIL import Image,ImageDraw,ImageFont

FONT = "C:/windows/Fonts/msyh.ttc"
box = Image.new("RGB", (10, 10))
draw = ImageDraw.Draw(box)

text = "数学周测成绩良好，基础较扎实，望及时整理错题并加强薄弱环节练习。"
print("这段文字有",len(text),"个字")

for size in (24, 20, 18):
    font = ImageFont.truetype(FONT,size)
    w = draw.textlength(text,font=font)
    print(size, "号字 → 宽", round(w), "像素")