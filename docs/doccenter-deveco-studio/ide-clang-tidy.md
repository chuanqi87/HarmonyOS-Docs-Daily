[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-clang-tidy)

[]()[]()  
# Clang-Tidy代码检查（C/C++）
 

DevEco Studio支持通过内置的Clang-Tidy和自定义的Clang-Tidy对C/C++代码进行静态检查，以及支持配置检查规则，帮助开发者快速发现C++编码的问题。
 
[]()[]()
#### 检查规则配置

当前支持通过三种方式配置检查规则。
 
 
[]()[]()
#### [h2]方式一：在Clang-Tidy Checks中配置


- 在菜单栏进入File > Settings...（macOS系统为DevEco Studio > Preferences/Settings...）> Languages & Frameworks > C/C++，勾选Use clang-tidy via clangd to enable the following checks选项。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/-oSrwqGwQSGBTRyUGUDVWw/zh-cn_image_0000002838591247.png)
 



- 在选项下方添加检查规则，多条规则用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。


添加检查规则时，可点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/X3bukgHGRlmYi0jfAdoQKQ/zh-cn_image_0000002838591243.png)按钮展开规则填写框，在不同行添加规则。添加完成后点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/sLljz2HZRDSL2HZK_1eDOw/zh-cn_image_0000002810431346.png)按钮，多条规则会自动用英文逗号隔开。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/0A1tWgsuSPebx4XRTJNs-w/zh-cn_image_0000002810431338.png)
 



 
 
[]()[]()
#### [h2]方式二：在 .clang-tidy文件中配置


- 在工程根目录中或在编辑器中搜索找到并打开 .clang-tidy文件。

- 在Checks字段中添加检查规则，多条规则使用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/DjCs1O9pTjOMHD_ij7qUhQ/zh-cn_image_0000002810431342.png)
 



 
 
[]()[]()
#### [h2]方式三：在Inspection-checks中配置


- 通过如下两种方法进入Inspect Code。



- 在工程目录顶部或工程目录中任意文件，单击鼠标右键选择Inspect Code...。

- 在菜单栏点击Code > Inspect Code...。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/VU7gcaNpTnWfEeT4B2A1zw/zh-cn_image_0000002838711257.png)
 



- 点击Configure... > CPP > clang-tidy，在checks中添加检查规则，多条规则使用英文逗号隔开，检查规则具体请参考[Clang-Tidy Checks网站](https://releases.llvm.org/19.1.0/tools/clang/tools/extra/docs/clang-tidy/checks/list.html)。


添加检查规则时，可点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Aik5JAnEQS28epgcEfh2oA/zh-cn_image_0000002810431330.png)按钮展开规则填写框，在不同行添加规则。添加完成后点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/jUDplw-xRfCo5TxTWtfLlg/zh-cn_image_0000002838591249.png)按钮，多条规则会自动用英文逗号隔开。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/zpJdoDIKTkO6v15PWYlJ7Q/zh-cn_image_0000002810591328.png)
 



 
 
[]()[]()
#### 通过内置Clang-Tidy检查代码

使用内置Clang-Tidy进行代码自动实时检查和手动检查。
 
 
[]()[]()
#### [h2]自动实时检查

生效规则
 
若勾选了live update（show in “Current File”），自动实时检查时，[Clang-Tidy Checks](#section386618116187)、[.clang-tidy文件](#section158716295189)和[Inspection-checks中](#section841663417181)配置的规则均生效；若不勾选live update（show in “Current File”），自动实时检查时，[Clang-Tidy Checks](#section386618116187)和 [.clang-tidy文件](#section158716295189)中配置的规则生效。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/xK9xsRkjRE65nfX5i2VZ-A/zh-cn_image_0000002810591340.png)
 
操作步骤
 
代码编辑时，工具自动提示语法错误等，将鼠标放置在错误代码处会显示详细的错误信息。
 
 
[]()[]()
#### [h2]手动检查

生效规则
 
手动检查时，仅[Inspection-checks中配置的规则](#section841663417181)生效。
 
操作步骤
 

- 通过如下两种方法，进入手动检查入口。



- 在工程目录顶部或工程目录中任意文件，单击鼠标右键选择Inspect Code...。

- 在菜单栏点击Code > Inspect Code...。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/oeesO7QTQSScuHM8XaXEkQ/zh-cn_image_0000002810431334.png)
 



- 指定检查范围，如整个工程、某个模块或者具体文件，单击Analyze按钮执行代码检查。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/UjR6JMT8RMuMMmbCpLwQmQ/zh-cn_image_0000002810591336.png)
 



- 检查完成后在界面左下方可查看告警文件和告警信息，点击告警信息可跳转至具体代码位置，开发者可在界面右下方代码区和上方代码区编辑修改。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/6JkiDSjBQHaadDG5DtI56g/zh-cn_image_0000002838591257.png)
 



 
 
[]()[]()
#### 通过自定义Clang-Tidy检查代码

从26.0.0版本开始，支持使用自定义Clang-Tidy进行代码自动实时检查和手动检查。
 
生效规则
 

- 勾选Prefer .clang-tidy files over IDE settings时，自动实时检查和手动检查时，[.clang-tidy文件中配置的规则](#section158716295189)生效。

- 不勾选Prefer .clang-tidy files over IDE settings时，自动实时检查和手动检查时，[Inspection-checks中配置的规则](#section841663417181)生效。

 
操作步骤
 

- 在菜单栏进入File > Settings...（macOS系统为DevEco Studio > Preferences/Settings...）> Languages & Frameworks > C/C++，勾选Use external Clang-Tidy instead of the built-in one，添加clang-tidy.exe程序文件。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/MW3siEs9SwGiHMMvjPWAXQ/zh-cn_image_0000002838711265.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/IvN3VbNSQs65tTLdnWEswg/note_3.0-zh-cn.png) 

clang-tidy.exe可从DevEco Studio安装目录中获取。
 

 



- 选择生效规则和开启实时检查。



- 进入clang-tidy界面，若勾选Prefer .clang-tidy files over IDE settings， [.clang-tidy文件中配置的规则](#section158716295189)生效；若不勾选Prefer .clang-tidy files over IDE settings，[Inspection-checks中配置的规则](#section841663417181)生效。

- 若勾选live update（show in “Current File”），会开启自动实时检查；若不勾选，需要手动检查，手动检查操作具体请参考[内置Clang-Tidy的手动检查](#section1395112325376)。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/tdEiMpGORf6XP-vwxDKFFg/zh-cn_image_0000002838591255.png)
