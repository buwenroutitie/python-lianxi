import sys
from pingyu import xie_pingyu
lines = []
from PIL import Image, ImageDraw, ImageFont
FONT = "C:/windows/Fonts/msyh.ttc"
PASS_LINE = 60
class Student():
    def __init__(self,name,scores):
        self.name = name
        self.scores = scores

    def average(self):
        total = 0
        for s in self.scores:
            total = total + s
        return total/len(self.scores)

try:
    students = []
    with open("students.txt", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            name = parts[0]
            scores = []
            for p in parts[1:]:
                scores.append(int(p))
            students.append(Student(name, scores))
except FileNotFoundError:
    print("找不到 students.txt，请确认它和 chengjidan.py 在同一个文件夹")
    sys.exit()
except ValueError:
    print("students.txt 里有不是数字的内容，请检查分数那一列")
    sys.exit()
except UnicodeDecodeError:
    print("students.txt 的编码不是 UTF-8，请用 VS Code 另存为 UTF-8")
    sys.exit()

if len(students) == 0:
    print("students.txt 里没有读到任何学生，请检查文件内容")
    sys.exit()

print("正在生成评语，每个学生要等几秒……")
count = 0
for student in students:
    count = count + 1
    print("  正在写第", count, "个：", student.name)
    try:
        student.pingyu = xie_pingyu(student.name, round(student.average(), 1))
    except Exception:
        student.pingyu = "（这次没写出来）"

lines.append("姓名\t平均分\t名次\t状态\t评语")
for student in students:
    avg = student.average()

    rank = 1
    for other in students:
        if other.average() > avg:
            rank = rank + 1

    if avg >= PASS_LINE:
        status = "及格"
    else:
        status = "不及格"

    student.rank = rank
    student.status = status
    lines.append(f"{student.name}\t{avg}\t{rank}\t{status}\t{student.pingyu}")

total = 0
for student in students:
    total = total + student.average()
lines.append(f"班级平均分:{total/len(students)}")

best = students[0]
worst = students[0]
for student in students:
    if student.average() > best.average():
        best = student
    if student.average() < worst.average():
        worst = student
lines.append(f"最高分:{best.name} {best.average()}")
lines.append(f"最低分:{worst.name} {worst.average()}")

pass_count = 0
for student in students:
    if student.average() >= PASS_LINE:
        pass_count = pass_count + 1
lines.append(f"及格人数:{pass_count}/{len(students)}")

rate = pass_count/len(students)*100
lines.append(f"及格率:{round(rate,1)}%")

for line in lines:
    print(line)

with open("chengjidan.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")

n = len(students)
row_h = 36
rows_y = 192
stats_y = rows_y + n * row_h + 24
W, H = 1280, stats_y + 5 * row_h + 30
img = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(img)

font_title = ImageFont.truetype(FONT, 32)
font_body = ImageFont.truetype(FONT, 24)
font_comment = ImageFont.truetype(FONT, 20)

draw.text((40, 24), "高一（3）班 周测成绩单", font=font_title, fill="black")

draw.text((40, 100), "姓名", font=font_body, fill="black")
draw.text((170, 100), "平均分", font=font_body, fill="black")
draw.text((300, 100), "名次", font=font_body, fill="black")
draw.text((430, 100), "状态", font=font_body, fill="black")
draw.text((560, 100), "评语", font=font_body, fill="black")

draw.line((40, 168, 1240, 168), fill="black", width=2)

y = rows_y
for student in students:
    draw.text((40, y), student.name, font=font_body, fill="black")
    draw.text((170, y), f"{student.average()}", font=font_body, fill="black")
    draw.text((300, y), f"{student.rank}", font=font_body, fill="black")
    draw.text((430, y), student.status, font=font_body, fill="black")
    draw.text((560, y), student.pingyu, font=font_comment, fill="black")
    y = y + 36

draw.line((40, stats_y - 12, 1240, stats_y - 12), fill="black", width=2)

stats = [
    f"班级平均分：{total/len(students)}",
    f"最高分：{best.name} {best.average()}",
    f"最低分：{worst.name} {worst.average()}",
    f"及格人数：{pass_count}/{len(students)}",
    f"及格率：{round(rate,1)}%",
]

y = stats_y
for stat in stats:
    draw.text((40, y), stat, font=font_body, fill="black")
    y = y + 36

img.save("chengjidan.png")
print("图片已保存：chengjidan.png")

