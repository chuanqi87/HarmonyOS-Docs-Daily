[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-code-completion)

[]()[]()  
# 代码生成/补全
 

[]()[]()
#### 代码自动补全

提供代码的自动补全能力，编辑器工具会分析上下文，并根据输入的内容，提示可补全的类、方法、字段和关键字的名称等，支持模糊匹配。
 
自动补全功能默认按最短路径进行排序，如仅需按照最近使用过的类、方法、字段和关键字等名称提供补全内容排序，可以在File > Settings（macOS为DevEco Studio > Preferences/Settings） > Editor > General > Code Completion 中勾选“Sort suggestions by recently used”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/HY4TTZUySEeHsjAEgWALiA/note_3.0-zh-cn.png) 

若已勾选代码补全按最近使用排序但未生效，请检查Code Completion页面，确保“Sort suggestions alphabetically”已取消勾选。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/XmKioCxNR0KFvOXMK6RTRg/zh-cn_image_0000002838590927.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/GDot4po7QEK7GLmsmBCdrg/zh-cn_image_0000002810431016.gif)
 
 
[]()[]()
#### 快速覆写父类

DevEco Studio提供Override Methods，辅助开发者根据父类模板快速生成子类中的方法，提升开发效率。将光标放于子类定义位置，使用快捷键Ctrl+O（macOS为Control+O），或右键单击Generate...，选择Override Methods，指定需要覆写的对象（方法、变量等），点击OK将自动生成该对象的覆写代码。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/zWuy0XP-TgOlT0l2JXS78w/zh-cn_image_0000002810431014.png)
 
 
[]()[]()
#### 快速生成构造器

编辑器支持为类快速生成一个对应的构造函数。
 
在类中使用快捷键Alt+Insert（macOS为Command+N），或单击鼠标右键选择Generate...，在弹窗中选择Constructor，选择一个或多个需要生成构造函数的参数，点击OK。若选择Select None，则生成不带参数的构造器。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/mWrSuNjNQD6_iuaTed2_dg/zh-cn_image_0000002810591008.gif)
 
 
[]()[]()
#### 快速生成get和set方法

编辑器支持为类成员变量或对象属性快速生成get和set方法。
 
将光标放置在当前类中，单击右键选择Generate...>Getter and Setter，或者使用快捷键Alt+Insert（macOS为Command+N），在菜单中选择Getter and Setter，快速生成get()和set()方法。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/ZUtq0Q1oRhOeGM6kiR65rQ/zh-cn_image_0000002810431018.gif)
 
 
[]()[]()
#### 快速生成声明信息到Index文件

编辑器支持将HSP和HAR模块中变量、方法、接口、类等需要对外暴露的信息，通过Generate...>Declarations功能，批量在Index.ets文件中进行声明，便于其他模块调用。
 
在HSP或HAR模块内的文件编辑界面，单击右键选择Generate...>Declarations，或者使用快捷键Alt+Insert（macOS为Command+N），在菜单中选择Declarations，按住快捷键Ctrl并选择需要声明的变量名、方法名、接口名、类名等，即可在模块的Index.ets文件中批量生成相应的声明信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/Mv2H-I3LStmu5Jysm7lC3g/zh-cn_image_0000002838590925.gif)
