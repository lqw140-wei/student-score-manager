
import json
DATA_FILE = "students.json"
def load_students():
    try:
        with open(DATA_FILE, "r", encoding="utf_8") as file:
            students = json.load(file)
        print("已加载", len(students), "名学生。")
        return students
    except FileNotFoundError:
        print("数据文件损坏，已创建成绩管理系统。")
        return []
def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2, ensure_ascii=False)
students = load_students()
while True:
    print("\n===== 学生成绩管理系统 =====")
    print("1.添加学生")
    print("2.查看所有学生")
    print("3.计算平均分")
    print("4.统计及格人数")
    print("5.删除学生")
    print("6.退出系统")
    print("===================")

    choice_str = input("请输入你的选择（1-6）")
    try:
        choice = int(choice_str)
    except ValueError:
        print("请输入数字！")
        continue
    #功能1：添加学生
    if choice == 1:
        name = input("请输入学生姓名：")
        score_str = input("请输入学生成绩：")
        try:
            score = int(score_str)
        except ValueError:
            print("成绩必须是数字！")
            continue
        student = {"姓名": name,"成绩": score}
        students.append(student)
        save_students(students)
        print("学生", name, "的成绩", score, "已添加！")
    #功能2：查看所有学生
    elif choice == 2:
        if len(students) == 0:
            print("目前没有学生，快去添加。")
        else:
            print("所有学生如下：")
            for i in range(len(students)):
                s = students[i]
                print(i, ".", s["姓名"], " - ", s["成绩"], "分")
    #功能3：计算平均分
    elif choice == 3:
        if len(students) == 0:
            print("目前没有学生，无法计算平局分。")
        else:
            total = 0
            for s in students:
                total = total + s["成绩"]
            average = total / len(students)
            print("共有", len(students), "名学生，平均分是：", average)
            #功能4：统计及格人数
    elif choice == 4:
        if len(students) == 0:
            print("目前没有学生，无法统计。")
        else:
            pass_count = 0
            for s in students:
                if s["成绩"] >= 60:
                    pass_count = pass_count + 1
            print("共有", len(students), "名学生，及格人数为：", pass_count)
    elif choice == 5:
        if len(students) == 0:
            print("还没有学生，无法删除。")
        else:
            print("当前学生列表：")
            for i in range(len(students)):
                s = students[i]
                print(i, ".", s["姓名"], " - ", s["成绩"],"分")
            index_str = input("请输入要删除的学生编号：")
            try:
                index = int(index_str)
            except ValueError:
                print("请输入有效的数字编号！")
                continue
            if 0 <= index < len(students):
                removed = students.pop(index)
                save_students(students)
                print("已删除学生：", removed["姓名"]," - ",removed["成绩"], "分" )
            else:
                print("无效的编号！")
    elif choice == 6:
        print("退出系统,再见！")
        break
    else:
        print("无效选择，请输入1-6之间的数字。")




