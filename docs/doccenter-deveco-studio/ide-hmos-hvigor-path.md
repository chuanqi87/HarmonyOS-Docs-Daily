[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-path)

[]()[]()  
# 自定义.hvigor目录路径
 

.hvigor目录默认位于用户目录下：/storage/Users/currentUser/.hvigor
 
若默认目录的磁盘空间不足，开发者需要自定义.hvigor目录路径，可通过以下方式配置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/7QFL1j-RTR2BzVWvUwJTdw/note_3.0-zh-cn.png) 

自定义.hvigor目录时，不能包含空格。
 

 

- 打开终端工具，执行以下命令。
```bash
vim ~/.zshrc
```
 

- 添加HVIGOR_USER_HOME环境变量。
```bash
export HVIGOR_USER_HOME=~/xx  #本处路径请替换为.hvigor目录的绝对路径
```
 

- 保存并关闭文件，使用source命令重新加载.zshrc配置文件。
```bash
source ~/.zshrc
```
