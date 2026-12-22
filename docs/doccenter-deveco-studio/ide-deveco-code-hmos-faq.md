[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-hmos-faq)

[]()[]()  
# 鸿蒙电脑版DevEco Code常见问题
 

[]()[]()
#### 在鸿蒙电脑版DevEco Code执行命令时，提示“Permission denied：node”

问题现象
 
执行安装命令或检验环境搭建等命令时，提示没有node权限。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Hkk6A1XLRs23T0PXHF9wRg/zh-cn_image_0000002810591714.png)
 
可能原因
 
配置环境变量时，未使用命令行解压命令行工具commandline-tools-harmonyos-xxx.tar.gz，而是直接鼠标右键解压，导致压缩包中的文件执行权限和软链接丢失，Node.js环境变量添加失败。
 
解决措施
 
在终端中执行以下命令，对命令行工具解压。更多请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install#section193914295163)。
 
```shell
tar -zxvf commandline-tools-harmonyos-xxx.tar.gz
```
 
 
[]()[]()
#### 启动鸿蒙电脑版DevEco Code时，提示"Local credentials are corrupted"

问题现象
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/ou2l4UcZR1qEO2FRxDJEsg/zh-cn_image_0000002838711653.png)
 
可能原因
 
在鸿蒙电脑终端Shell和DevEco Studio中使用DevEco Code时，登录信息独立存放。
 
当终端Shell和DevEco Studio交叉使用DevEco Code时，在一个平台登录，需先清除另一个平台的登录信息。
 
解决措施
 

- 在终端中执行以下命令清除登录信息。
```screen
deveco auth reset
```
 

- 打开环境变量配置文件。
```screen
vim ~/.zshrc
```
 

- 添加XDG_CONFIG_HOME环境变量，使鸿蒙电脑终端Shell和DevEco Studio中的DevEco Code的登录信息存放到同一个位置。
```shell
export XDG_CONFIG_HOME=~/.config    # ~/.config用户可自定义为其它路径
```
 

 
 
[]()[]()
#### 在鸿蒙电脑执行npm install -g @deveco/deveco-code@stable命令报错

问题现象
 
在鸿蒙电脑上执行npm install -g @deveco/deveco-code@stable命令安装DevEco Code时，有报错提示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/GzcjtmQNT82UEWB-xcXHDA/zh-cn_image_0000002838711655.png)
 
可能原因
 
鸿蒙电脑版DevEco Code只发布了尝鲜版，未发布稳定版。
 
解决措施
 
通过npm install -g @deveco/deveco-code命令安装尝鲜版。
 
 
[]()[]()
#### 在鸿蒙电脑DevEco Studio中安装DevEco Code时，提示“无法运行来自非应用市场的扩展程序”

问题现象
 
在鸿蒙电脑DevEco Studio中安装DevEco Code时，弹窗提示“无法运行来自非应用市场的扩展程序”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/C8bR0OmWQVmVtiF71UaQqg/zh-cn_image_0000002838591631.png)
 
可能原因
 
鸿蒙电脑的安全策略与防护机制，导致无法直接运行非应用市场的扩展程序。
 
解决措施
 
点击弹窗中的去设置 > 隐私和安全，开启运行来自非应用市场的扩展程序后，重新安装DevEco Code。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/dOVFZ5srQGuqM2TKf2Ai1w/zh-cn_image_0000002810591718.png)
 
 
[]()[]()
#### 在鸿蒙电脑DevEco Studio中安装DevEco Code时，提示“由于网络问题，DevEco Code安装失败，请调整网络后再次尝试”

问题现象
 
在鸿蒙电脑DevEco Studio中安装DevEco Code时，报安装失败。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/ZTZVN03ZT1aDGh7lmyYv2A/zh-cn_image_0000002838711649.png)
 
可能原因
 
原因一：安装时，使用npm官方源或淘宝镜像源外的其他镜像源，导致安装失败。
 
原因二：安装时使用npm官方源，由于国内网络访问npm官方仓库速度较慢，导致安装失败。
 
解决措施
 
方式一：安装时使用淘宝镜像源，提升访问npm仓库速度。
 
```screen
npm install -g @deveco/deveco-code --registry=https://registry.npmmirror.com
```
 
方式二：将全局替换为淘宝镜像后，再执行安装命令，提升访问npm仓库速度。
 
```screen
npm config set registry https://registry.npmmirror.com
npm install -g @deveco/deveco-code
```
 

 
 
[]()[]()
#### 在鸿蒙电脑DevEco Studio中升级或卸载DevEco Code失败

问题现象
 
在鸿蒙电脑DevEco Studio中升级或卸载DevEco Code失败，显示method为unknown。
 

- 升级：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/BNm1GxupQH6r6Vcvc1Uf4g/zh-cn_image_0000002810431720.png)
 

- 卸载：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/iBtUDV_ySfW7oCLhmHUPWA/zh-cn_image_0000002838711647.png)
 

 
可能原因
 
使用其他来源（如DevNode-OH）的node，未使用DevEco Studio或Command Line Tools中自带的node。
 
解决措施
 
重新配置环境变量，具体请参考[搭建环境（鸿蒙电脑）](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install#section193914295163)。
 
 
[]()[]()
#### 在鸿蒙电脑DevEco Code中，实名后依然无法通过实名制验证

问题现象
 
在鸿蒙电脑DevEco Code中，实名后依然无法通过实名制验证,  登录已经实名的账号后，界面依然进入到实名制界面。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/1NPCpetuQ2ax64L058annw/zh-cn_image_0000002810591722.png)
 
可能原因
 
本地缓存的认证信息已经过期，需要重置刷新。
 
解决措施
 
在终端中输入deveco auth reset重置认证信息后，重新登录。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/vph3gZTNSbiho8n1OvLnbg/zh-cn_image_0000002810591720.png)
