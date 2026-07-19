import pefile


def check_dll_exports(dll_path):
    try:
        # 加载 DLL 文件
        pe = pefile.PE(dll_path)

        print(f"🔍 正在解析 {dll_path} 的导出函数...\n")
        print("-" * 30)

        # 遍历并打印所有导出的函数名
        if hasattr(pe, 'DIRECTORY_ENTRY_EXPORT'):
            for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
                if exp.name:
                    print(f"👉 {exp.name.decode('utf-8')}")
        else:
            print("❌ 这个 DLL 没有任何导出函数！可能是个假文件。")

        print("-" * 30)

    except FileNotFoundError:
        print("❌ 找不到 DLL，请检查路径对不对！")
    except Exception as e:
        print(f"❌ 解析出错：{e}")


if __name__ == "__main__":
    # 把这里的名字换成你实际的 dll 文件名
    check_dll_exports("./ghub_device.dll")