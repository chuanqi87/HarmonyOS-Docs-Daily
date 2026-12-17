[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-analysis-kit-faq-0012)

[]()[]()  
# 如何解决Mac电脑不能识别hdc命令的问题
 

Q：如何解决Mac电脑不能识别hdc命令的问题？
 
A：解决方法如下：

- 环境变量因素的解决方法参考如下：

- 点击屏幕左上角的苹果图标，转到系统设置中的“用户与群组”。

- 按住Ctrl键，点击左侧窗格中的用户账户名称，然后选择“高级选项”。

- 点击“Login Shell”下拉框，然后选择“/bin/bash”以将Bash作为默认shell。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/Btamwm3OStmtCavru4pNxQ/zh-cn_image_0000002801603103.png)
 

 

- 非环境变量因素的解决方法参见：

- 打开终端，输入 cd ~。

- 使用 sudo vim .bash_profile 命令编辑文件。

- 在文档底部输入：
[]()[]()export PATH=${PATH}:Sdk/default/base/toolchains
 
按下Esc键退出，然后在下方输入:wq保存并退出。
 

- 运行 source .bash_profile 命令以加载环境变量。

- 输入 hdc -v，显示版本信息即表示可用。

 

 
 
参考链接：[常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#常见问题)。
