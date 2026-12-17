[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-next-code-refactoring)

[]()[]()  
# 代码重构
 

[]()[]()
#### ArkTS/TS代码重构

 
[]()[]()
#### [h2]安全删除

编辑器支持安全删除功能，帮助开发者安全地删除代码中的标识符对象（变量、函数或类等）或删除指定文件。在删除前，编辑器会先在代码中搜索对该对象的引用，如果存在引用，编辑器将提示开发者进行必要的检查和调整。
 
使用方式：在编辑器内选中需要删除的标识符对象，右键单击重构，选择安全删除，单击确认后将自动检查当前对象在代码中被引用的情况，点击查看引用可查看具体使用的代码内容，点击删除将直接删除该对象的定义。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/morv4chRQgmUF3Akfv_1Pg/zh-cn_image_0000002798591280.png)
 
 
[]()[]()
#### [h2]代码重命名

代码编辑支持重命名功能，可以快速更改变量、函数、类、类成员等相关标识符及文件、文件夹的名称，并同步到整个工程中对其进行引用的位置。
 
使用方式：选中需要重新命名的标识符（变量、类、接口、函数等），右键单击重构 > 重命名（或快捷键Shift+F6），在弹框中输入新的标识符名称，点击重命名完成变量重命名。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/e1IDZlHyT_mfTFZi63ADmg/zh-cn_image_0000002827191127.png)
 
代码重命名支持预览功能。在重命名弹窗中点击预览，编辑器左侧的预览列表中查看变量被引用的位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/109rC-4KQF6od5GMGV5xDA/note_3.0-zh-cn.png) 

若ArkTS文件中存在C++接口调用，使用Rename进行重命名时，C++文件中涉及的函数名也会被重命名。
 

 
 
[]()[]()
#### [h2]代码提取

在编辑器中支持将函数内、类方法内等区域代码块或表达式，提取为新变量（Variable）、方法/函数（Method）、常量（Constant）、接口（Interface）、变量（Variable）或类型别名（Type Alias）。准确便捷地将所选区域代码从当前作用域内进行提取，提升编码效率。选中所需要提取的代码块，右键单击重构，选择需要提取的类型。
 

- 将选中的表达式提取为变量（Variable）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/HWgRq8AARrqMDadiSVUHzw/zh-cn_image_0000002798591288.gif)
 

- 将选中的单行表达式提取为常量（Constant）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/thKrPueZStaQPbOhFaAxCg/zh-cn_image_0000002827031169.gif)
 

- 将选中颜色、字体、间距和图标提取为资源（Resource）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Jb6zWFZtTieBfxkxT5Vh9A/zh-cn_image_0000002827031171.gif)
 

- 将选中的代码块或完整语句提取为方法/函数（Method）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/RqxFgvQwQXW2mwzlLjoEJQ/zh-cn_image_0000002798591286.gif)
 
在ArkTS语言中，也支持将组件调用代码块提取为@Builder装饰器装饰方法，组件属性调用表达式则可提取为@Styles或@Extend装饰器装饰方法。选中需要提取的组件或属性，右键单击重构，选择提取函数，组件私有属性可提取为@Extend装饰的方法，通用属性可提取为@Styles或@Extend装饰的方法。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Ux5TYEIqRCqYQsTQ2KGtoA/zh-cn_image_0000002798591282.gif)
 

- 将选中的对象自变量提取为接口（Interface）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/pTb0dqmzSq-hyyHTyIut8A/zh-cn_image_0000002798591284.gif)
 

 
 
[]()[]()
#### [h2]代码转换

编辑器内提供Convert重构能力，支持Convert between named imports and namespace imports等高频转换操作，辅助开发者高效重构代码，提升代码质量。
  

表1 Refactor-Convert功能支持清单
 | 
功能
   | 
说明
   | 
使用方法
   | 
支持转换的源码类型
  
  
 | 
Convert to class
   | 
将JS源码中的function转换为符合ES6标准的类
   | 
点击或选中function名，右键单击重构> 转换，在弹窗中选择转换的方式。
   | 
JS
  
 
 | 
Convert to anonymous function
   | 
将箭头函数转换为匿名函数
   | 
选中箭头函数赋值变量，右键单击重构> 转换，在弹窗中选择转换的方式。
   | 
JS/TS
  
 
 | 
Convert to named function
   | 
将箭头函数转换为普通函数
   | 
选中箭头函数赋值变量，右键单击重构> 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
 
 | 
Convert to arrow function
   | 
将匿名函数转换为箭头函数
   | 
选中匿名函数赋值变量，右键单击重构 > 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
 
 | 
Convert default export to named export
   | 
支持named export和default export相互转换
   | 
完整选中export default语句，右键单击重构 > 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
 
 | 
Convert named export to default export
   | 
完整选中export语句，右键单击重构 > 转换，在弹窗中选择转换的方式。
  
 
 | 
Convert named imports to namespace import
   | 
支持在命名import和命名空间import形态间转换
   | 
完整选中import语句，右键单击重构 > 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
 
 | 
Convert namespace import to named imports
   | 
完整选中命名空间import语句，右键单击重构 > 转换，在弹窗中选择转换的方式。
  
 
 | 
Convert to template string
   | 
将字符串转换为模板字面量
   | 
选中字符串或完整表达式，右键单击重构 > 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
 
 | 
Convert to optional chain expression
   | 
将判空逻辑转换为可选链式调用
   | 
选中连续判空表达式，右键单击重构 > 转换，在弹窗中选择转换的方式。
   | 
JS/TS/ArkTS
  
  
 
 
 
[]()[]()
#### C++代码重构

编辑器提供C++代码重构能力，当前支持交换if分支、添加using声明等使用场景下的重构能力，提升开发效率。
 
 
[]()[]()
#### [h2]交换if分支

编辑器支持在选中if-else完整代码块的情况下，实现对if-else代码块的位置交换，并对条件取反。
 
使用约束
 

- 需要重构的代码块必须为完整的if-else代码结构，{}不能省略；

- if-else中的statement包含嵌套if-else语句时，只反转最外层的if-else语句。对于if() -else if()-else() 结构，仅支持对最后一层if-else结构进行交换；

- 不支持赋值语句的判断条件取反。

 
使用方式
 
编辑器内选择需要转换的代码区域，右键单击重构 > 代码操作，选择Swap if branches，对原有if条件取反，并交换if-else原代码块顺序。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ZYjUD_dyTaGbe33r75sf7g/zh-cn_image_0000002827031177.gif)
 
 
[]()[]()
#### [h2]将语句转为原始字符串

编辑器提供重构能力，支持将带有 \n, \t, \", \\, \'五类转义字符的字符串转换为原始字符串。当前仅支持标准字符串，不支持 u8""等其他字符串。
 
在编辑器内选择字符串代码区域，右键单击重构 > 代码操作，选择Convert to raw string，将语句转换为原始字符串。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/eKxxvX_qTACVp8O31GjZbA/zh-cn_image_0000002798751202.gif)
 
 
[]()[]()
#### [h2]定义构造函数

编辑器提供重构能力，支持为类的成员变量生成默认的构造函数。
 
规格限制
 

- 不支持未初始化成员变量的类

- 不支持在（class标识符，类名，大括号）以外的位置触发

- 不支持类已存在有入参的构造函数

 
使用方法：在类的定义的类名处，右键单击重构 > 代码操作，选择Define constructor，为成员变量定义一个构造函数。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/OsNzDCwiR0-7b1BOx8Tfew/zh-cn_image_0000002827191131.gif)
 
 
[]()[]()
#### [h2]提取表达式到变量

在编辑器内，选中需要提取的表达式范围，右键单击重构 > 代码操作，选择Extract subexpression to variable，支持提取表达式到变量。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/e2vpqrw6Q4-w39wr-VcS7Q/zh-cn_image_0000002827191129.gif)
 
 
[]()[]()
#### [h2]移除namespace

光标停留在需要移除的namespace处，右键单击重构 > 代码操作，选择Remove using namespace, re-qualify names instead进行移除，可以避免命名冲突，提高代码可读性。![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/L0fudi7YRRSW0ylmdt_dRQ/zh-cn_image_0000002827031175.gif)
 
 
[]()[]()
#### [h2]添加using声明

编辑器内，光标停留在需要添加using声明处，右键单击重构 > 代码操作，选择Add using-declaration for ff and remove qualifier完成使用using定义类型别名。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/SW2TEyE8S5C_vf_iLc36VQ/zh-cn_image_0000002798751204.gif)
 
 
[]()[]()
#### [h2]auto自动展开

在auto关键字处右键单击重构 > 代码操作，选择Replace with deduced type，可以使用推断类型替换auto类型。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/k81doH5eQsCNAPabAwxkxQ/zh-cn_image_0000002798751206.gif)
 
 
[]()[]()
#### [h2]声明隐式成员

编辑器支持在类中声明隐式复制/移动成员。光标停留在需要生成的类处，右键单击重构 > 代码操作, 选择Declare implicit copy/move members。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/h72kg9c9R7qRskCmMr0e-g/zh-cn_image_0000002827031173.gif)
