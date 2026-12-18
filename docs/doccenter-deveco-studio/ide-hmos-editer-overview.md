[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-editer-overview)

[]()[]()  
# 代码阅读
 

鸿蒙电脑DevEco Studio支持使用多种语言进行应用/元服务的开发，包括ArkTS、JS和C/C++。在编写应用/元服务阶段，可以通过掌握代码编写的各种常用技巧，来提升编码效率。
 
[]()[]()
#### 代码高亮

支持对代码的关键字、运算符、字符串、类、标识符、注释等进行高亮显示。通过切换主题，代码高亮的颜色也会随之变化。开发者可以在文件 > 设置 > 应用程序 > 外观中切换主题，当前支持深色模式和浅色模式两种，选择主题之后，代码会有不同的高亮显示效果。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/lcDGAbXcTQGdznqp4JzDcQ/zh-cn_image_0000002838367133.png)
 
 
[]()[]()
#### 代码跳转

支持对代码中引用的类、方法、参数、变量等名称跳转到定义处、实现处以及引用位置。
 
 
[]()[]()
#### [h2]跳转到定义位置

在编辑器中，可以按住Ctrl键，鼠标单击代码中引用的类、方法、参数、变量等名称，会自动跳转到定义位置；也可以在名称处点击鼠标右键，在弹框中选择转到 > 转到定义（或单击快捷键Ctrl+B），跳转到定义位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/rN_r07i7SU2cTOm-E368Uw/zh-cn_image_0000002838447143.gif)
 
 
[]()[]()
#### [h2]跳转到实现位置

在编辑器中，选中引用的类、方法、参数、变量等名称后单击鼠标右键，在弹窗中选择转到 > 转到实现（或使用快捷键Ctrl+Alt+B）跳转到实现位置  。若变量名有多个实现，在弹窗中可选择想要查看的实现位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/OnSa4aOaT4yMAelytSFg6g/zh-cn_image_0000002838367125.png)
 
 
[]()[]()
#### [h2]跳转到引用位置

在编辑器中，选中引用的类、方法、参数、变量等名称后单击鼠标右键，在弹框中选择转到 >转到引用（或使用快捷键Ctrl+Shift+B），可以跳转到变量被引用位置。若有多处引用，在弹窗中可选择想要查看的引用位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/EBtCOwV_QDihjAsNofejEA/zh-cn_image_0000002838367135.png)
 
 
[]()[]()
#### 跨语言跳转

支持在声明或引用了Native接口的文件中（如d.ts）跨语言跳转至其对应的C++函数，从而提升混合语言开发的开发效率。开发者可以选中接口名称单击右键，在弹出的菜单中选择转到 >转到实现（或使用快捷键Ctrl+Alt+B）实现跨语言跳转。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/4qvWQfytQ7KD5noZw82HQQ/zh-cn_image_0000002810167204.png)
 
 
[]()[]()
#### 代码格式化

代码格式化功能可以帮助开发者快速地调整和规范代码格式，提升代码的美观度和可读性。默认情况下，DevEco Studio已预置了代码格式化的规范，也可以个性化设置各个文件的格式化规范，设置方式如下：在文件 > 设置 > 扩展下，选择ArkTS/JavaScript/TypeScript，然后自定义格式化规范即可。
 
若想要快速对整个文件的代码进行格式化，可以点击鼠标右键，在弹框中选择格式化文档（或使用快捷键Ctrl+Shift+L） ；若想要对选定范围的代码进行格式化，可以选中代码并点击鼠标右键，在弹窗中选择格式化选中内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/Gm_z3nC8T7ylYvZ-fQDm-g/zh-cn_image_0000002838447139.png)
 
 
[]()[]()
#### 代码折叠

单击编辑器左侧边栏的折叠和展开按钮对代码块进行快速折叠和展开操作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/1zAGAzmISvOpSDMgTDR08Q/zh-cn_image_0000002838447123.gif)
 
 
[]()[]()
#### 代码快速注释

支持对选择的代码块进行快速注释，使用快捷键Ctrl+/进行快速注释，对于已注释的代码块，再次使用快捷键Ctrl+/取消注释。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/r-H6B75lRLaQh02MUBwiKQ/zh-cn_image_0000002838447117.gif)
 
 
[]()[]()
#### 代码查找

 
[]()[]()
#### [h2]在文件中查找

支持开发者在当前文件中快速查找目标代码，操作步骤如下：
 

- 打开目标文件，使用快捷键Ctrl+F打开查找界面。

- 输入需要查找的代码字符串，支持通过大小写匹配、全字符匹配或正则匹配缩小搜索范围。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/IMixs1cCQpCd4DiTuBttZg/zh-cn_image_0000002810167212.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/A6PHBp3eT2meal1E6fT5EA/note_3.0-zh-cn.png) 

点击搜索框左侧箭头（或使用快捷键Ctrl+R）展开查找界面，在上面输入框和下面输入框分别输入代码字符串和替换的字符串，点击替换逐个替换文件中字符串，点击替换全部替换文件中所有字符串。
 

 
 
[]()[]()
#### [h2]在项目中查找

支持在整个项目中查找特定的文本或代码片段，操作步骤如下：
 

- 在左侧菜单栏中点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/Y-ElDTj-S4uctbRq4ZZCZA/zh-cn_image_0000002838447125.png)打开查找界面，在搜索框中输入查找内容后，编辑器会在项目中匹配并显示所有搜索结果，点击查找界面右上角![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/Yvwk7BU8RiCRS8hwHlzi7w/zh-cn_image_0000002838447141.png)收起搜索结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/TYOSNrB_QMKC_y2uOHlaqw/zh-cn_image_0000002838367129.gif)
 

- 支持通过文件类型和搜索范围过滤搜索结果。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/bXxYvRqASk2staEI85ybNw/zh-cn_image_0000002810167202.png)
 

- 点击搜索框右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/C-QliOsyRzquQ-Lzfpcrig/zh-cn_image_0000002810327194.png)支持替换操作，选择替换全部替换所有匹配内容。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/EXODMVPLQ7a7GPi1bqw2Mg/zh-cn_image_0000002810327178.png)
 

 
 
[]()[]()
#### [h2]全局查找

支持文件名、符号、命令及文本的全局查找。通过连续点击两次Shift快捷键，打开代码查找界面，在搜索框中输入需要查找内容，下方窗口实时展示搜索结果。单击查找的结果可以快速打开所在文件的位置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/U0rYhj4RS0iVQ5ZQyXfLgQ/zh-cn_image_0000002838367131.png)
 
 
[]()[]()
#### 函数注释生成

DevEco Studio支持在函数定义处，快速生成对应的注释。在函数定义的代码块前，输入"/**"+回车键，快速生成注释信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/gCRmEN1HS3uuJsckc21Rgg/zh-cn_image_0000002838447137.gif)
 
 
[]()[]()
#### 文件引用查找

DevEco Studio提供对文件或文件夹的查找引用，可以帮助开发者快速查看某个文件或文件夹被引用的位置，便于后续进行代码重构。
 
选中文件或文件夹，单击鼠标右键选择查找用法。在左侧搜索窗口查看文件被引用的位置，点击引用位置自动跳转到对应文件中。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/o5_PGfyAR9m9ENNNJpP_hw/zh-cn_image_0000002838367109.png)
 
 
[]()[]()
#### 字体设置

编辑器支持开发者设置字体，选择文件 > 设置(或使用快捷键Ctrl+Alt+S打开)，在设置界面点击编辑器 > 字体，设置字体大小、字体样式和制表符大小。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/BT-QvyzeRD2iBQ_tjoc5eA/zh-cn_image_0000002838367123.png)
