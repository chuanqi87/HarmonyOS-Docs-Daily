[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-device-file-explorer)

[]()[]()  
# 访问设备文件
 

开发者可以使用设备文件浏览器，在鸿蒙电脑DevEco Studio上进行文件新建、删除、上传、下载等操作，而无需使用命令行，提升开发效率，当前支持普通文件视图与应用沙箱视图两种模式。
 
[]()[]()
#### 使用场景


- 查看设备上的文件列表及基本信息。

- 在设备上搜索文件及文件夹。

- 在设备上新建、删除文件。

- 从本地上传文件到设备上，从设备上下载文件到本地。

 
 
[]()[]()
#### 使用约束


- 已连接设备。

- 不支持访问无权限目录，新建、删除、上传、下载文件受设备权限约束。

- 文件新建、删除、上传、下载操作时，每次只能选中一个目录或文件，不支持多选。

- 不支持文件拖拽。

- 不支持文件修改。如需对文件进行修改，需下载至本地，在本地修改后再上传至设备。

- 应用需为debug应用才可使用沙箱视图查看文件结构、对应用沙箱内的文件/文件夹进行新建、删除、上传或下载操作。

 
 
[]()[]()
#### 操作步骤


- 在编辑器右侧点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/pUvyFRwtRUWbh3iPf4UA3A/zh-cn_image_0000002827031245.png)图标打开设备文件浏览器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/WacVj4hqTBOyWJR5DNFrlQ/zh-cn_image_0000002798751270.png)
 

- 从下拉列表中选择设备（设备需已连接）。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/agFiJIIBR0iNs-UpIalHng/zh-cn_image_0000002827191197.png)
 

- 选择设备后，显示文件/文件夹列表，可进行以下操作：

- 右键单击目录或文件，进行新建/删除操作。

- 右键单击下载将选定的文件或目录下载到本地，右键单击上传将本地文件上传到设备指定目录。

- 在搜索框中输入关键字，可以对目录和文件进行搜索。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/gfQt5_U8TcimAic3OwWyHQ/zh-cn_image_0000002827031247.png)
 

- 双击某个文件可在DevEco Studio中将其打开。打开文件会默认下载文件到临时目录，关闭文件后，临时文件将被删除。

- 如果通过命令行方式上传文件到设备后，需要右键对应文件夹，选择刷新后（或点击顶部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/1iW5IdDMRWamrSsqs-J11Q/zh-cn_image_0000002798751272.png)刷新按钮）才可以在设备文件浏览器窗口中显示该文件。

 

 
 
[]()[]()
#### 普通文件视图

普通文件视图将按照设备的真实物理路径显示当前设备上的文件结构。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/iS1I0JnLSNugWP19Q2xrDA/zh-cn_image_0000002798591356.png)
 
 
[]()[]()
#### [h2]公共目录

用户的桌面、文档、下载等公共目录位于/storage/media/100/local/files/Docs路径下，支持删除、上传、下载操作。
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/5l-CpIDzTiudOjj_-mVs2w/zh-cn_image_0000002798591358.png)
 
[]()[]()
#### 应用沙箱视图

连接真机设备，将调试应用推送到设备上并运行。点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/AqxMf-H3Q2uhBycHvpuV4A/zh-cn_image_0000002798591354.png)显示调试签名应用列表。
 
应用沙箱视图将按照应用的沙箱文件路径显示应用的沙箱文件结构，支持文件的新建、删除、上传、下载等操作。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Km_Uy28yRrOuZsdEekphug/zh-cn_image_0000002827031243.png)
