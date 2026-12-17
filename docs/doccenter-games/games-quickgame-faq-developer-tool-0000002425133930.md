[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-developer-tool-0000002425133930)

[]()[]()  
# 快游戏开发者工具
 

[]()[]()
#### 如何使用工具自带的adb

问题现象
 
若adb端口被占用，或者adb版本不兼容工具自带的adb命令时，运行/调试快游戏时会出现如下报错信息：
```screen
could not install *smartsocket* listener: cannot bind to 0.0.0.0:5038: 通常每个套接字地址(协议/网络地址/端口)只允许使用一次
```
 
 
或者出现如下报错信息：
```screen
adb server version(xxx) doesn't match this client（xxx）
```
 
 
解决方案
 
建议使用快游戏开发者工具自带的adb，具体操作步骤如下：
 

- 在CMD窗口执行如下命令行，关闭电脑中默认的adb进程。
```screen
adb kill-server
```
 

- 在环境变量中配置工具安装路径下的Huawei QuickGameAssistant\resources\app\extensions\quickgame-toolkit\lib\toolkit，并置顶该环境变量，确保优先使用快游戏开发者工具自带的adb。

- 在CMD窗口中执行如下命令行：
```screen
adb version
```
 
如下图显示表示配置成功。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/_1iTDKz5Qt2ZhkPzzVfCIw/zh-cn_image_0000002425295034.png)
 

- 重启快游戏开发者工具，尝试运行/调试等功能。

 
 
[]()[]()
#### 安装后打开时提示来自身份不明的开发者

问题现象
 
安装成功并打开Mac版本的快游戏开发者工具后，弹出来自不明开发者的提示窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/-StQbDJET0ObTayGoeVUsQ/zh-cn_image_0000002458813733.png)
 
解决方案
 
请按照如下步骤打开工具：
 

- 选择“访达 > 应用程序”，找到Huawei QuickGameAssistant。

- 右键点击Huawei QuickGameAssistant图标，在下拉菜单中点击“打开”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/FFkAsno6SZuKoYaUIeuupg/zh-cn_image_0000002458773877.png)
 

- 在弹出的提示窗口中点击“打开”，即可成功打开Mac版本的快游戏开发者工具。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/F-JH_mwjQgiKIqK4rGU6Fg/zh-cn_image_0000002425135170.png)
 

 
 
[]()[]()
#### 如何解决运行/调试过程中出现白屏或黑屏现象

问题定位
 
使用不同的证书运行/调试同一个快游戏可能会出现白屏或黑屏的现象，这是因为证书冲突。
 
解决方案
 
您可以尝试清除花瓣轻游缓存后再重新运行/调试快游戏。
 
 
[]()[]()
#### 如何解决下载sdk失败的问题


- 请检查无线WIFI或有线网线是否连接好。

- 若网络受限，是否正确配置开发者工具代理。

- 根据网络是否受限，是否正确配置NPM代理。

- 请检查是否正确配置nodejs环境变量、配置Java环境变量。

 
 
[]()[]()
#### 如何解决打包失败的问题

若网络受限，且配置代理会篡改证书。您可以根据错误日志里面提供的信息，将下载网站的证书用命令行配置到java中。
 

- 在JDK 17的安装目录下打开jre/lib/security文件夹，将.crt或.pem格式的证书文件复制到security文件夹中。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/ND2Zxfw7Srev-ta8jjyhJw/note_3.0-zh-cn.png) 

添加证书时需要保证证书的真实性和可信度，否则可能会导致安全问题。建议仅添加自己信任的网站证书。
 

 

- 打开JDK 17的控制台，输入如下命令行，确定要添加的证书。
```screen
// <alias>为证书别名，可以自定义；<certificate_file>为证书文件名。
keytool -import -alias <alias> -keystore cacerts -file <certificate_file>
```
 

- 输入JDK 17的keystore密码，默认为changeit。

- 确认添加证书，输入yes。

- 成功添加后，输入如下命令行，再输入keystore密码，即可查看已添加的证书列表。
```screen
keytool -list -keystore cacerts
```
 

- 重新前往快游戏开发者工具中打包元服务。

 
 
[]()[]()
#### 如何查看工具详细的报错日志

请前往C盘用户的AppData\Roaming\QuickGameAssistant\logs路径下查看日志，AppData属于隐藏文件夹，您可以根据日志中的错误字段定位并解决问题。
 
 
[]()[]()
#### 解决Hap调试包安装失败的问题

问题现象
 
在执行hdc app install安装命令行时，若出现adb: error: failed to get feature set：no devices/emulators found错误：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/dAOBZSSXTgSup4SEQSsa6Q/zh-cn_image_0000002757795990.png)
 
问题定位
 
可能因为hdc的端口和adb的端口有冲突。
 
解决方案
 

- 方案一：在Windows命令行窗口输入adb kill-server后，再执行hdc app install安装命令。该方案可以快速解决问题，但下次安装时可能还会报错。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/kIugZhIsTCakkfrYrUZFrw/zh-cn_image_0000002787354767.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/s2rqMhBmQZOw-AIyABKZLQ/note_3.0-zh-cn.png) 

您可以执行adb start-server重新拉起adb服务进程。
 

 

- 方案二：将系统环境变量中的adb和hdc的端口号设置为相同的端口号即可长期解决问题。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/hhN07rznQ2GUHwE4U693sQ/zh-cn_image_0000002787234969.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/N1tO9mSSTiO0xatl9At9KQ/zh-cn_image_0000002757636106.png)
