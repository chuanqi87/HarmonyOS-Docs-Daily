[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-har-publish)

[]()[]()  
# 发布共享包
 

[]()[]()
#### 发布HAR共享包

 
发布打包的HAR，可供其他开发者安装和引用。接下来将介绍如何发布HAR共享包。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/Fj4GwhEiQouNkmVvregxxg/note_3.0-zh-cn.png) 

OpenHarmony三方库中心仓仅支持HAR共享包发布，不支持HSP共享包发布。
 

 

- 在库模块中（与src文件夹同一级目录下），添加如下文件：

- 新建README.md文件：在README.md文件中必须包含包的介绍和引用方式，还可以根据包的内容添加更详细介绍。

- 新建CHANGELOG.md文件：填写HAR的版本更新记录。

- 添加LICENSE文件：LICENSE许可文件。

 

- 重新[编译库模块](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-har#section7892044183814)，生成*.har文件。

- 利用工具ssh-keygen生成公、私钥，可执行以下命令：
```screen
ssh-keygen -m PEM -t RSA -b 4096 -f ~/.ssh_ohpm/mykey 
```
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/mnvbgiYSSVeZtICS27LYFw/note_3.0-zh-cn.png) 


- ~/.ssh_ohpm/mykey 为私钥文件 mykey 的文件路径，按照实际情况指定。指定的私钥存储目录必须存在。

- 追加了.pub后缀的相应公钥文件会存放在和私钥相同的目录下。

- OHPM包管理器只支持加密密钥认证，请在生成公私钥时输入密码。

 

 

- 登录[OpenHarmony三方库中心仓](https://ohpm.openharmony.cn/#/cn/home)官网，单击主页右上角的个人中心， 新增OHPM公钥，将公钥文件（mykey.pub）的内容粘贴到公钥输入框中。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/aiCXu-dfTVSr9sTqLoPiCA/zh-cn_image_0000002810167030.png)
 

- 打开命令行工具，将对应私钥文件路径配置到 .ohpmrc 文件中 key_path 字段上，可执行以下命令进行配置：
```screen
ohpm config set key_path  ~/.ssh_ohpm/mykey
```
 

- 登录[OpenHarmony三方库中心仓](https://ohpm.openharmony.cn)官网，单击主页右上角的个人中心，复制发布码，获取发布码并配置到 .ohpmrc 文件中，可执行如下命令：
```screen
ohpm config set publish_id your_publish_id
```
 

- 执行如下命令发布HAR，<HAR路径>需指定为.har文件的具体路径。
```screen
ohpm publish <HAR路径>  
```
 

 
[]()[]()
#### 发布HSP共享包

如需在应用内共享HSP，需编译生成*.tgz包后，将HSP共享包上传至私仓。
 

- 点击编辑器上方![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/5SVRkXdJTpq6dQV9ViReYw/zh-cn_image_0000002810167028.png)图标，在下拉菜单中选择Product配置，将构建模式切换成release模式。更多请参考[指定构建模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-compilation-options-customizing-guide#section192461528194916)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/hR2BG8SOQuOmJVagEjxOhw/zh-cn_image_0000002810327018.png)
 

- 选中HSP模块的根目录，鼠标右键点击构建模块，启动构建。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/SjX_lVf5Q2iMwob0QfNZng/zh-cn_image_0000002810327016.png)
 
构建完成后，build目录下生成HSP包产物，其中.tgz用来上传至私仓。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/N1PPzXXYRaWtUeMcJUpluQ/zh-cn_image_0000002838446963.png)
 

- 将HSP共享包上传至私仓，具体参考[将三方库发布到 ohpm-repo](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-quickstart#section1710514092415)。
