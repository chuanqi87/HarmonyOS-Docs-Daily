[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-environment-config)

[]()[]()  
# 配置OHPM代理
 

鸿蒙电脑DevEco Studio开发环境依赖于网络环境，需要连接上网络才能确保工具的正常使用。一般来说，如果使用的是个人或家庭网络，是不需要配置代理信息的，部分企业网络受限的情况下，才需要配置代理信息。可通过如下步骤进入代理配置。
 

- 进入OHPM代理设置界面。

- 在打开了工程的情况下，单击界面右上角设置> 扩展 > Ohpm > 优化配置。

- 在欢迎页单击打开一个空目录或空文件，单击界面右上角设置> 扩展 > Ohpm > 优化配置。

 

- 配置OHPM设置。

- OHPM仓库：配置ohpm仓的地址信息。
```screen
https://ohpm.openharmony.cn/ohpm/
```
 

 

- HTTP代理：代理服务器信息。其中，主机名为代理服务器主机名或IP地址如下，端口号为代理服务器对应的端口号。如果需要配置账号密码，请使用如下格式进行配置：
```screen
http://user:password@proxy.proxyserver.com
```
 

- 启用HTTPS代理：同步配置HTTPS代理信息。

 
填写并勾选以上信息后，点击确认。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/4VerkJtWS32Su6eFTXR4pA/zh-cn_image_0000002792001076.png)
 

- 代理配置完成后，点击底部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/V2iq7rERQ5iCYMGxMAyq4g/zh-cn_image_0000002791841102.png)终端图标，可执行如下命令验证代理是否配置成功。执行结果如下图所示，则说明代理设置成功。
```screen
ohpm info @ohos/lottie
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/E3sOd8lwRUSlxak0Uu6fog/zh-cn_image_0000002820721045.png)
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/EHhljwLvTzmUZDhQ45jE9Q/note_3.0-zh-cn.png) 

ohpm默认校验registry仓库地址证书。如果环境检查中ohpm registry access出现'SELF_SIGNED_CERT_IN_CHAIN'或'UNABLE_TO_VERIFY_LEAF_SIGNATURE'等证书校验错误时，请查看[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/development-environment-faq-0005)解决证书校验错误问题。
 

 
在此界面配置的代理信息将写入“/storage/Users/currentUser/.ohpm”目录下的.ohpmrc文件。
 

- 进入/storage/Users/currentUser/.ohpm，打开.ohpmrc文件。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/V_8gtuUYTru1cCAXyHmpgw/note_3.0-zh-cn.png) 

在文件配置前，若此路径下无.ohpmrc文件，完成OHPM代理设置后会自动生成；若此路径下存在.ohpmrc文件，完成OHPM代理设置后会生成新.ohpmrc文件，原文件以备份形式存在。
 

 



- 修改ohpm仓库信息，示例如下所示：


```screen
registry=https://ohpm.openharmony.cn/ohpm/
```
 



- 修改ohpm代理信息，在http_proxy和https_proxy中，将user、password、proxyserver和port按照实际代理服务器进行修改。示例如下所示：


```screen
http_proxy=http://user:password@proxy.proxyserver.com:port
https_proxy=http://user:password@proxy.proxyserver.com:port
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/GQ-wv4pMRge_NAbUgISAdw/note_3.0-zh-cn.png) 

如果password中存在特殊字符，如@、#、*等符号，可能导致配置不生效，建议将特殊字符替换为ASCII码，并在ASCII码前加百分号%。常用符号替换为ASCII码对照表如下：
 

- !：%21

- @：%40

- #：%23

- $：%24

- &：%26

- *：%2A

 

 



- 将ohpm配置到环境变量中。



- 
在此电脑 > 属性 > 高级系统设置 > 高级 > 环境变量中，在系统或者用户的PATH变量中，添加ohpm安装位置下bin文件夹的路径。默认路径为：DevEco Studio安装目录\tools\ohpm。
 

 



- 代理配置完成后，下载并打开[命令行工具](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-command-line-tools)，执行如下命令验证网络是否正常。


```screen
ohpm info @ohos/lottie
```
 
执行结果如下图所示，则说明代理设置成功。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/KJ7uHbiWQ_WUMzyh98xDcQ/zh-cn_image_0000002820721043.png)
