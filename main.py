from todo import Todo
import json
def print_menu():
    print("""
=========================
ToDoアプリ
=========================
1. 一覧表示
2. 追加
3. 削除
4. 完了
5. 保存
6. 終了
=========================    
""")

def show_todo_lists(todo_lists):
    print("""
=========================
ToDoリスト
=========================    
""")
    for number , todo in enumerate(todo_lists,start=1):
        if todo.is_completed :
            print(f"{number}:[ ☑️ ] {todo.name}")
        else:
            print(f"{number}:[    ] {todo.name}") 

def save_todos(todo_lists):
    data = []
    for todo in todo_lists:
        data.append({
            "name":todo.name ,
            "is_completed":todo.is_completed})
    with open("todo.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def load_todos():
    try:
        with open("todo.json","r", encoding="utf-8") as file:
            data = json.load(file)
        todo_lists = []
        for item in data:
            todo = Todo(item["name"]) 
            if item["is_completed"]:
                todo.complete()
            todo_lists.append(todo)
        return todo_lists 
    except FileNotFoundError:
        return []             


todo_lists = load_todos()

while True:
    try:
        print_menu()
        menu_number = int(input("メニューより数字を入力して下さい。:"))
    except ValueError:
        print("数字を入力して下さい。")
        continue
    if not 1 <= menu_number <= 6:
        print("メニューより1~6の数字を入力して下さい。:")
        continue

    if menu_number == 1:
        if len(todo_lists) == 0:
            print("タスクが追加されていません。")
            continue
        show_todo_lists(todo_lists)
         

    elif menu_number == 2:
        while True:
            input_todo = input("タスクを入力してください(終了:e):")
            if input_todo == "e":
                break
            if input_todo == "":
                print("タスクを入力してください。")
                continue
            if input_todo.isdigit():
                print("タスクは文字で入力して下さい。")
                continue
            todo = Todo(input_todo)
            todo_lists.append(todo)
            print(f"{todo.name}は追加されました。")

    elif menu_number == 3:
        if len(todo_lists) == 0:
            print("タスクが追加されていません。")
            continue
        while True:
            show_todo_lists(todo_lists)
            delete_input_todo = input("削除するタスクをインデックス番号を確認して、入力して下さい。(終了:e)")
            if delete_input_todo == "e":
                break
            try:
                delete_todo_number = int(delete_input_todo)
            except ValueError:
                print("数字を入力して下さい。")
                continue
            if not 1 <= delete_todo_number <= len(todo_lists):
                print("該当するインデックス番号がありません。")
                continue
            todo = todo_lists[delete_todo_number -1] 
            del todo_lists[delete_todo_number -1]
            print(f"{todo.name}は削除されました。")
            break        

    elif menu_number == 4:
        if len(todo_lists) == 0:
            print("タスクが追加されていません。")
            continue
        while True:
            show_todo_lists(todo_lists)
            input_done_todo = input("完了したタスクをインデックス番号を確認して、入力して下さい。(終了:e)")
            if input_done_todo == "e":
                break
            try:
                done_todo_number = int(input_done_todo)
            except ValueError:
                print("数字を入力して下さい。")
                continue
            if not 1 <= done_todo_number <= len(todo_lists):
                print("該当するインデックス番号がありません。")
                continue
            todo =  todo_lists[done_todo_number -1]
            if todo.is_completed:
                print("そのタスクはすでに完了しています。")
                continue
            todo.complete()
            print(f"{todo.name}は完了されました")
            break
    elif menu_number == 5:
        save_todos(todo_lists)
        print("保存しました。")
    else:
        save_todos(todo_lists)
        print("保存して終了します。")
        break                    