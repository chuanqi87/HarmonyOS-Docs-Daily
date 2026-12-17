[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-guide-0000002271160549)

[]()[]()  
# Upload Management API指南
 

应用信息填写完整后，您需要准备应用的相关文件，例如APP软件包，以及应用的图标、介绍图片、视频文件等。您通过Upload Management API可以将上传应用文件改为服务器对服务器上传，相对于HarmonyOS 开发者中心上传文件的上传速度更快，且不受您个人设备所在网络的限制。
 
上传文件的具体流程如下：
 

- 获取上传文件地址
[]()[]()在上传文件前，调用[获取上传文件地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-url-0000002236201294)接口获取文件上传的地址。
 

- 上传文件
[]()[]()调用[上传文件](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-upload-file-0000002271160621)接口将文件上传到华为文件服务器。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/uqQwKcJBT9qDmwew7zcKWQ/note_3.0-zh-cn.png) 

如果上传文件超过接口的文件大小上限，则需要调用分片上传相关接口进行上传。
 

 
分片上传文件的具体流程如下：
 

- 调用[分片上传初始化](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-init-0000002271000677)接口进行初始化。

- 使用objectId和nspUploadId调用[获取分片上传地址](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-uploadurl-0000002236041490)接口获取上传地址。

- 调用[上传分片实体](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-upload-0000002236201298)接口上传分片到已获取的上传地址。

- 上传完所有分片后，调用[合并分片](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-upload-api-obbfile-compose-0000002271160625)接口合并所有分片。
