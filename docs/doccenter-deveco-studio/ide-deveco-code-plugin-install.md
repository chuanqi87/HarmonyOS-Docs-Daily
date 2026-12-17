[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-install)

[]()[]()  
# 快速入门
 

[]()[]()
#### 环境准备（Windows/macOS）


- DevEco Studio版本要求：DevEco Studio 6.0.0、DevEco Studio 6.0.1、DevEco Studio 6.0.2、DevEco Studio 6.1.0、DevEco Studio 6.1.1、DevEco Studio 26.0.0 Beta2及以上版本。

- DevEco Code插件依赖CodeGenie，需要在DevEco Studio菜单栏点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，搜索和启用CodeGenie插件。CodeGenie插件默认已启用。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/v2OQmtKkTX2kw8Wc2vhAgQ/zh-cn_image_0000002821743175.png)
 

 
 
[]()[]()
#### 环境准备（鸿蒙电脑）

在设置 > 隐私和安全 > 高级，开启允许来自非应用市场的应用开关。
 
若未开启允许来自非应用市场的应用开关，会导致DevEco Code新建会话失败，需要重启DevEco Studio。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/a012hdE6RvG56SpLCgnCNQ/zh-cn_image_0000002795880980.png)
 
 
[]()[]()
#### 安装和更新

 
[]()[]()
#### [h2]一键安装


- 在DevEco Studio左侧边栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/4edTE-Z0Qa-yYqAh38oiJQ/zh-cn_image_0000002792863252.png)图标，打开DevEco Code。

- 点击Install Now安装DevEco Code插件。若未登录请先点击Sign in，在华为账号登录页面完成登录。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/ZMPrbP9eSxagZZQwp6mw8g/zh-cn_image_0000002821823167.png)
 

- 点击Installation complete.Restart IDE.，重启DevEco Studio后开始使用。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/7JtAyRvaRRK1EVo2MFbFwA/note_3.0-zh-cn.png) 


- 若Windows/macOS版DevEco Studio的左侧边栏未出现![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/rbQFt-VLSfS37eyYCwFdiQ/zh-cn_image_0000002793023236.png)图标，需先点击弹窗中的立即更新，升级CodeGenie版本后，再安装DevEco Code插件。

- 鸿蒙电脑版DevEco Code插件安装后，无需重启DevEco Studio，即可开始使用。

 

 
 
[]()[]()
#### [h2]本地安装

鸿蒙电脑版DevEco Code不支持该功能。
 
可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-code)获取最新的DevEco Code插件版本，并根据下载中心页面工具完整性指导进行完整性校验。插件安装包的存放路径不能包含中文字符。
 
DevEco Code插件版本需与DevEco Studio版本相匹配，具体对应关系如下：
 

- DevEco Studio 6.0.0、DevEco Studio 6.0.1、DevEco Studio 6.0.2、DevEco Studio 6.1.0、DevEco Studio 6.1.1支持安装DevEco Code Plugin 6.1.1 Release版本。

- DevEco Studio 26.0.0 Beta2及以上版本支持安装DevEco Code Plugin 26.0.1 Beta1及以上版本。

 

 
下载完成后，插件安装包无需解压，依照下方步骤进行安装：
 

- 在DevEco Studio菜单栏，点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/6FZ2XGeeRF6rJM5N9zgJHA/zh-cn_image_0000002821823169.png) > Install Plugin from Disk…安装本地插件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/SbiU504qTKmOTzcWBFQg2A/zh-cn_image_0000002821823183.png)
 

- 在弹出的文件选择窗口中，选择未解压的插件包的存放位置，点击OK确认安装插件。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/bhfFuVxdTd63aXeB1KaggQ/zh-cn_image_0000002821743167.png)
 

- 在DevEco Studio左侧边栏点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/ykPmmSzwToWl9PGcAWkNDA/zh-cn_image_0000002793023232.png)图标，登录后开始体验DevEco Code。

 
 
[]()[]()
#### [h2]更新

鸿蒙电脑版DevEco Code不支持该功能。
 
进入File > Settings（macOS为DevEco Studio > Preferences/Settings） > CodeGenie > General页面，勾选Auto Update，可以自动升级插件配置。开启自动升级后，若管理台配置的插件可以静默升级，且系统检测到插件需要更新时，插件会自动升级；若管理台配置的插件不支持静默升级，会有弹框提示用户手动升级。未开启自动升级，也会有弹框提示用户手动升级。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/ae_L3L9lSZ-xmIGD9HWoAQ/zh-cn_image_0000002825297763.png)
 
 
[]()[]()
#### 会话管理


- 新建会话：点击顶部New Conversation，即可创建新会话。

- 重命名会话：在会话标题上右键，点击Rename，即可输入新的会话名称。

- 收藏会话：在会话标题上右键，点击Favorite，即可收藏或者取消收藏。

- 归档会话：在会话标题上右键 ，点击Archive，即可归档。鸿蒙电脑版DevEco Code不支持该功能。

- 删除会话：在会话标题上点删除图标（鸿蒙电脑版DevEco Code为在会话标题上右键点击Delete），即可以删除会话。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/HtPrAT-gQ1ecS9U_gD1gug/zh-cn_image_0000002792863254.png)
 
 
[]()[]()
#### 会话交互

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/64FzRoDvTXGc4t8Ekxuqkw/zh-cn_image_0000002792863262.png)
 

 

- 发送消息：在输入框需求描述，按Enter或点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/jkKuLIRNRMKctcOnr1h6GA/zh-cn_image_0000002821743165.png)按钮发送后，等待回复。

- 停止生成：内容生成过程中，点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Y8U-rrofQ7upyuPy4atPgw/zh-cn_image_0000002821823181.png)按钮，即可停止生成。

- 查看历史输入对话：输入框为空时，通过键盘上/下方向键可浏览已发送的会话，包括附件和文件引用。

- 
添加上下文：为会话添加上下文帮助工具更准确地理解开发者需求，可通过如下方式添加：
 

- 方式一：在输入框中输入@符号，在弹出的项目文件搜索列表中选择所需文件，所选文件以标签形式显示在输入框上方（如@index.d.ts），问答时将自动读取所选文件内容。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/MSWhbnIzSQikVb0VRr-68w/zh-cn_image_0000002821823179.png)
 

- 方式二：点击输入框中＋按钮，可以添加文件或图片（格式包括PNG、JPG、GIF、WEBP），问答时将自动读取附件内容。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/wz9AdtX-QRCfVZx2acXzbQ/zh-cn_image_0000002793023218.png)
 

- 方式三：在编辑器选中代码后右键，选择DevEco Code > Quick Chat（鸿蒙电脑版DevEco Code为Add to DevEco Code），问答时将自动定位和读取所选代码行。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/rP2vqp8iR2qVjVnhJRm8XQ/zh-cn_image_0000002792863266.png)
 

 

 
 
[]()[]()
#### 模型切换

点击底部输入框的模型名称下拉框，即可切换模型；在搜索框输入模型名称快速过滤模型；点击Add model配置更多模型，配置模型具体请参考[配置Models](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-plugin-models)。鸿蒙电脑版DevEco Code不支持模型搜索功能。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/fvxvQRGVQJCGxbE_O9SMVQ/zh-cn_image_0000002821743173.png)
 
 
[]()[]()
#### Agent模式切换

在底部输入框点击Build后的下拉框，可切换不同Agent模式。Agent模式介绍请参考[Agent模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-agent)。
 
鸿蒙电脑版DevEco Code不支持Ask模式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/MAys_bf5ROypyMg6xSTKmA/zh-cn_image_0000002825301801.png)
 
 
[]()[]()
#### 快捷命令

 
在底部输入框输入"/"，即可调用斜杠命令，通过键盘上/下键选择不同命令，点击Enter确认和点击Esc退出命令。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/hqYLEpSyQKuYjGGt7VeCdg/zh-cn_image_0000002793023230.png)
