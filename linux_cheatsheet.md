# Linux 常用命令速查表

这是一份给初学者准备的简明速查表。每条命令都包含一句话用途和一个最简单示例。

## `pwd`

用途：显示当前所在目录。

示例：

```bash
pwd
```

## `ls`

用途：列出当前目录下的文件和文件夹。

示例：

```bash
ls
```

## `cd`

用途：进入指定目录。

示例：

```bash
cd week1_python_fastapi_foundation
```

## `mkdir`

用途：创建一个新目录。

示例：

```bash
mkdir demo_folder
```

## `rm`

用途：删除文件或目录。

示例：

```bash
rm old_file.txt
```

## `cp`

用途：复制文件或目录。

示例：

```bash
cp sample.txt sample_backup.txt
```

## `mv`

用途：移动文件，或者给文件改名。

示例：

```bash
mv old_name.txt new_name.txt
```

## `cat`

用途：直接在终端输出文件内容。

示例：

```bash
cat sample.txt
```

## `less`

用途：分页查看长文件内容。

示例：

```bash
less README.md
```

## `head`

用途：查看文件开头几行。

示例：

```bash
head sample.txt
```

## `tail`

用途：查看文件结尾几行。

示例：

```bash
tail sample.txt
```

## `grep`

用途：在文本中搜索关键字。

示例：

```bash
grep "FastAPI" README.md
```

## `find`

用途：按名字或条件查找文件。

示例：

```bash
find . -name "*.py"
```

## `ps`

用途：查看当前系统中的进程。

示例：

```bash
ps aux
```

## `top`

用途：实时查看系统资源和进程状态。

示例：

```bash
top
```

## `lsof`

用途：查看文件或端口被哪个进程占用。

示例：

```bash
lsof -i :8000
```

## `curl`

用途：向网址发送请求，常用于测试接口。

示例：

```bash
curl http://127.0.0.1:8000/ping
```

## 小提醒

- 删除命令 `rm` 要特别小心
- `cp` 是复制，`mv` 是移动或重命名
- 查看大文件优先用 `less`，不要总是用 `cat`
- 测试 API 时，`curl` 非常常用
