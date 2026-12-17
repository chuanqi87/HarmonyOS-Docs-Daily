[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-packing-0000002351893525)

[]()[]()  
# 打包快游戏
 

[]()[]()
#### Cocos Creator

菜单选择“项目 > 构建发布”，在“构建发布”窗口填写发布信息后点击“构建”即可在快游戏项目的\build\huawei\dist路径下生成RPK文件。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Bv_lHpGHS3Wbe-L4N0qyVA/zh-cn_image_0000002399804005.png)
 
 
[]()[]()
#### 低版本LayaAir

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/MWHGKaoXTKOITAU3RtT7Iw/note_3.0-zh-cn.png) 

若LayaAir引擎在2.8.0及以上版本，请参考[华为快游戏接入与发布调试指南](https://ldc2.layabox.com/doc/?language=zh&nav=zh-ts-5-9-1)打包快游戏。
 

 
若LayaAir引擎低于2.8.0版本，打包快游戏步骤如下：

- 下载[laya_project_demo.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261029101812.94888304803662786460934959657912:50001231000000:2800:BFC76E24FB7CAE0C83650F53EA9DD678B2962478CB26ECDB01B2719D250722EF.zip?needInitFileName=true)，提供如下两种打包成RPK文件的方式：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/5AWss2sJQy-U7oInVxuusg/caution_3.0-zh-cn.png) 

若未安装node.js，或node.js的安装版本小于6，请前往[NodeJS官网](https://nodejs.org/en/)下载安装。
 

 

- 方法一：node 命令方式。在命令行窗口输入如下命令：
```screen
// node {签名工具路径} {签名目录} {目标目录} {包名} {私钥} {证书}
node .\signtool\package\index.js .\web .\dist com.demo .\release\private.pem .\release\certificate.pem
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/xzByfd5CSwOcRUlhrUcQEg/zh-cn_image_0000002399684101.png)
 

- 方法二：buildrpk.bat脚本：

- 将生成的签名文件复制到laya发布后的release目录下。

- 将laya_project_demo中的buildrpk.bat脚本和signtool文件夹复制到laya发布后的release目录下。

- 双击运行buildrpk.bat，将在dist目录下生成RPK包。

 

 

 
 
 
[]()[]()
#### 低版本Egret

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/jGvErnnoQmiXHJIW8xkD8Q/note_3.0-zh-cn.png) 

若EgretLauncher版本大于等于1.2.1且引擎版本大于等于5.3.9 ，打包快游戏请参考打包指南。
 

 

- 下载[egret_project_demo.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261029101812.85538549917926660385319581352656:50001231000000:2800:D993DA1AE6A292E20B228F6804B6DCCEC96327E8D42EC4C761110E6A7898FBCB.zip?needInitFileName=true)，提供如下两种打包成RPK文件的方式：
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/_d-iADg8RZGs8y_C925wCg/caution_3.0-zh-cn.png) 

若未安装node.js，或node.js的安装版本小于6，请前往[NodeJS官网](https://nodejs.org/en/)下载安装。
 

 

- 方式一：node命令方式。在命令行窗口输入如下命令，其中signtool目录的内容可以从 egret_project_demo 中获取。
```screen
// node {签名工具路径} {签名目录} {目标目录} {包名} {私钥} {证书}
node .\signtool\package\index.js .\build .\dist com.demo .\release\private.pem .\release\certificate.pem
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/_gM-2QdZTyeVqsr0memygw/zh-cn_image_0000002399804013.png)
 

- 方式二：buildrpk.bat脚本：

- 将本地egret_project_demo中bin-release\web路径下的release文件夹、signtool文件夹、buildrpk.bat脚本复制到Egret当前项目的bin-release\web路径下，与build目录同级别。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/ub_qhunpSXmhNP-zoflMVA/note_3.0-zh-cn.png) 

复制到当前项目中的release文件夹、signtool文件夹、buildrpk.bat脚本需与在egret_project_demo中的存储路径保持一致。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/x66MwfyHQxqAAI12LqIUmQ/zh-cn_image_0000002366004304.png)
 

- 双击运行buildrpk.bat，将在dist目录下生成RPK文件。

 

 

 
 
[]()[]()
#### 相关链接

 
[]()[]()
#### [h2]FAQ

[快游戏加载资源场景，运行时卡屏报错](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-others-0000002425293774#section397430191311)
