[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup)

[]()[]()  
# 数据备份
 

数据迁移或者版本升级之前请务必进行数据备份，以免重要数据丢失，无法回滚。备份的内容包括ohpm-repo中<deploy_root>部署根目录内的数据、db元数据以及store三方包数据。
 
[]()[]()
#### 备份deploy_root部署根目录

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/XWmOmqC0TIuDeRmj-pV6yA/note_3.0-zh-cn.png) 

<deploy_root>：ohpm-repo部署根目录，默认的路径为：
 

- windows系统：~/AppData/Roaming/Huawei/ohpm-repo

- 其他操作系统：~/ohpm-repo

 

 
ohpm-repo在版本1.1.0之前不支持配置<deploy_root>，都采用默认值，若您的ohpm-repo支持且配置了<deploy_root>，请找到对应目录，并使用常用的压缩工具打包备份该目录。
 
如果配置文件中db，storage，logs和uplink的存储路径可配置，且存储位置不在ohpm-repo部署根目录<deploy_root>中，请找到对应目录进行数据备份。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/Ff8Gn-52QiW1WXoQC2ORfw/zh-cn_image_0000002838589957.png)
 

 
 
[]()[]()
#### 备份<包存储目录>和<mysql>

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/hxaKB6bZTIuDb7gd3B-aZA/note_3.0-zh-cn.png) 

如果您使用的是本地存储（配置文件中db为filedb本地存储，store为fs本地存储），在备份<deploy_root>时已经完成db和store的备份，请忽略该步骤。
 

 

- 如果您的配置项db使用了mysql存储，请根据配置的数据库名，备份结构和数据。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/NyCcmqxiTYeSNyYiXnCXZA/zh-cn_image_0000002838589959.png)
 

 

 

- 如果您的配置项store使用了Sftp存储或自定义存储插件存储，请根据配置的存储目录，进行备份（图片以sftp存储举例）

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/MPrDQ3l6QZKN4ozOfY3Q2w/zh-cn_image_0000002810430040.png)
