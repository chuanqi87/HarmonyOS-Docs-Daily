[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-install)

[]()[]()  
# 快速入门
 

[]()[]()
#### 环境准备（Windows/macOS）


- DevEco Studio版本要求：DevEco Studio 6.0.0、DevEco Studio 6.0.1、DevEco Studio 6.0.2、DevEco Studio 6.1.0、DevEco Studio 6.1.1、DevEco Studio 26.0.0 Beta2及以上版本。

- DevEco Code插件依赖CodeGenie，需要在DevEco Studio菜单栏点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，搜索和启用CodeGenie插件。CodeGenie插件默认已启用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/IXmk_dbnQuKmUyi6gnlDjw/zh-cn_image_0000002808766603.png)
 

 
 
[]()[]()
#### 环境准备（鸿蒙电脑）

在设置 > 隐私和安全 > 高级，开启允许来自非应用市场的应用开关。
 
若未开启允许来自非应用市场的应用开关，会导致DevEco Code新建会话失败，需要重启DevEco Studio。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/BwseVRImQQa20xEnDKG3Rw/zh-cn_image_0000002824400181.png)
 
 
[]()[]()
#### 安装和更新

 
[]()[]()
#### [h2]一键安装


- 在DevEco Studio左侧边栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/TmndDTHuTNOmWqExtvGVRg/zh-cn_image_0000002808766607.png)图标，打开DevEco Code。

- 点击Install Now安装DevEco Code插件。若未登录请先点击Sign in，在华为账号登录页面完成登录。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/SHpygYTTQgaXg7fmYjRraw/zh-cn_image_0000002821941261.png)
 

- 点击Installation complete.Restart IDE.，重启DevEco Studio后开始使用。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/AwZlnfu-TB2k7SAuxKZisw/note_3.0-zh-cn.png) 


- 若Windows/macOS版DevEco Studio的左侧边栏未出现![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/_YoJexziQ-66nltQNn1SAA/zh-cn_image_0000002793261316.png)图标，需先点击弹窗中的立即更新，升级CodeGenie版本后，再安装DevEco Code插件。

- 鸿蒙电脑版DevEco Code插件安装后，无需重启DevEco Studio，即可开始使用。

 

 
 
[]()[]()
#### [h2]本地安装

鸿蒙电脑版DevEco Code不支持该功能。
 
可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-code)获取最新的DevEco Code插件版本，并根据下载中心页面工具完整性指导进行完整性校验。插件安装包的存放路径不能包含中文字符。
 
DevEco Code插件版本需与DevEco Studio版本相匹配，具体对应关系如下：
 

- DevEco Studio 6.0.0、DevEco Studio 6.0.1、DevEco Studio 6.0.2、DevEco Studio 6.1.0、DevEco Studio 6.1.1支持安装DevEco Code Plugin 6.1.1 Release版本。

- DevEco Studio 26.0.0 Beta2及以上版本支持安装DevEco Code Plugin 26.0.1 Beta1及以上版本。

 

 
下载完成后，插件安装包无需解压，依照下方步骤进行安装：
 

- 在DevEco Studio菜单栏，点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/sEjfi9wRRgS9zLpkJYtYCA/zh-cn_image_0000002779407052.png) > Install Plugin from Disk…安装本地插件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Le6FDdaaRbSowP45_3thvw/zh-cn_image_0000002779567022.png)
 

- 在弹出的文件选择窗口中，选择未解压的插件包的存放位置，点击OK确认安装插件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/Y1PILMISQLuBJ28izhpSBg/zh-cn_image_0000002808766597.png)
 

- 在DevEco Studio左侧边栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/USzqZYa8RwuxyZ4RBlYOCQ/zh-cn_image_0000002808886693.png)图标，登录后开始体验DevEco Code。

 
 
[]()[]()
#### [h2]更新

鸿蒙电脑版DevEco Code不支持该功能。
 
进入File > Settings（macOS为DevEco Studio > Preferences/Settings） > CodeGenie > General页面，勾选Auto Update，可以自动升级插件配置。
 
开启自动升级后，若管理台配置的插件可以静默升级，且系统检测到插件需要更新时，插件会自动升级；若管理台配置的插件不支持静默升级，会有弹框提示用户手动升级。未开启自动升级，也会有弹框提示用户手动升级。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/TCJT91kIQ0Kpj6Fp1pM2lw/zh-cn_image_0000002808766615.png)
 
 
[]()[]()
#### 会话管理


- 新建会话：点击顶部New Conversation，即可创建新会话。

- 重命名会话：在会话标题上右键，点击Rename，即可输入新的会话名称。

- 收藏会话：在会话标题上右键，点击Favorite，即可收藏或者取消收藏。

- 归档会话：在会话标题上右键 ，点击Archive，即可归档。鸿蒙电脑版DevEco Code不支持该功能。

- 删除会话：在会话标题上点删除图标（鸿蒙电脑版DevEco Code为在会话标题上右键点击Delete），即可以删除会话。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/VujQO7saTcaS3eGdgd1-OQ/zh-cn_image_0000002793101334.png)
 
 
[]()[]()
#### 会话交互

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/4S-Y7SUySUa56ex7799BOQ/zh-cn_image_0000002783548358.png)
 

 

- 发送消息：在输入框需求描述，按Enter或点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/XA0IGCecSV214xUMdOB-zQ/zh-cn_image_0000002779407042.png)按钮发送后，等待回复。

- 停止生成：内容生成过程中，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/PKKVq8SpQhSh4u2IBwmZpA/zh-cn_image_0000002808886695.png)按钮，即可停止生成。

- 查看历史输入对话：输入框为空时，通过键盘上/下方向键可浏览已发送的会话，包括附件和文件引用。

- 
添加上下文：为会话添加上下文帮助工具更准确地理解开发者需求，可通过如下方式添加：
 

- 方式一：在输入框中输入@符号，在弹出的项目文件搜索列表中选择所需文件，所选文件以标签形式显示在输入框上方（如@index.d.ts），问答时将自动读取所选文件内容。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/T-uxe5wqQI2PKPFSHwp6cw/zh-cn_image_0000002812947819.png)
 

- 方式二：点击输入框中＋按钮，可以添加文件或图片（格式包括PNG、JPG、GIF、WEBP），问答时将自动读取附件内容。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/lByKxbTgRFemkgXHn9fjvg/zh-cn_image_0000002783708300.png)
 

- 方式三：在编辑器选中代码后右键，选择DevEco Code > Quick Chat（鸿蒙电脑版DevEco Code为Add to DevEco Code），问答时将自动定位和读取所选代码行。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/7z5YskXBR1SPu8ZcoZE_mw/zh-cn_image_0000002779407054.png)
 

 

 
 
[]()[]()
#### 模型切换

点击底部输入框的模型名称下拉框，即可切换模型；在搜索框输入模型名称快速过滤模型；点击Add model配置更多模型，配置模型具体请参考[配置Models](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-models)。鸿蒙电脑版DevEco Code不支持模型搜索功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/r8nDRHm3T8a6qvot6qYQ9A/zh-cn_image_0000002779567028.png)
 
 
[]()[]()
#### Agent模式切换

在底部输入框点击Build后的下拉框，可切换不同Agent模式。Agent模式介绍请参考[Agent模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-agent)。
 
鸿蒙电脑版DevEco Code不支持Ask模式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/lql7kSQLSUOmv54_qNrd-Q/zh-cn_image_0000002812947047.png)
 
 
[]()[]()
#### 快捷命令

 
在底部输入框输入"/"，即可调用斜杠命令，通过键盘上/下键选择不同命令，点击Enter确认和点击Esc退出命令。![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/cX09NjY4TlCLC6AbYEEmCg/zh-cn_image_0000002783548360.png)
