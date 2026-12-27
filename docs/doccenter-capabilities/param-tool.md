[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/param-tool)

[]()[]()  
# param工具
 

param是为开发人员提供用于操作系统参数的工具，该工具只支持标准系统。
  
[]()[]()
#### 环境要求


- 获取hdc工具，执行hdc shell。

- 正常连接设备。

 
  
[]()[]()
#### param工具命令列表
 


 | 选项  | 说明 
  
 | -h  | 获取param支持的命令。 
 
 | ls [-r] [name]  | 显示匹配name的系统参数信息。带"-r"则根据参数权限获取信息，不带"-r"则直接获取参数信息。 
 
 | get [name]  | 获取指定name系统参数的值；若不指定任何name，则返回所有系统参数。 
 
 | set name value  | 设置指定name系统参数的值为value。 
 
 | wait name [value] [timeout]  | 同步等待指定name系统参数与指定值value匹配。value支持模糊匹配，如"*"表示任何值，"val*"表示只匹配前三个val字符。timeout为等待时间（单位：s），不设置则默认为30s。 
 
 | save  | 保存persist参数到工作空间。 
  
 
 
  
[]()[]()
#### 获取param支持的命令


- 
获取param支持的命令，命令格式如下：
  
```bash
param -h
```
  

 
  
[]()[]()
#### 获取系统参数信息


- 
显示匹配name的系统参数信息，命令格式如下：
  
```bash
param ls [-r] [name]
```
  
示例
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/B5jUqfzKTeKGj8xW93HK2Q/zh-cn_image_0000002843778297.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/VqcOvpfZQ7-_opnF5Aj2nw/zh-cn_image_0000002815738506.png)
  
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/qPOCMFNaSrmMWEi6kbNeZw/zh-cn_image_0000002815578536.png)
  

 
  
[]()[]()
#### 获取系统参数的值


- 
获取指定name系统参数的值，命令格式如下：
  
```bash
param get [name]
```
  
示例
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/iwE1QWcrTT-TiOUe6YO81A/zh-cn_image_0000002843858279.png)
  

 
  
[]()[]()
#### 设置系统参数的值


- 
设置指定name系统参数的值为value，命令格式如下：
  
```bash
param set name value
```
  
示例
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/h04FiccLTgm2Hy12YkFCfA/zh-cn_image_0000002843778299.png)
  

 
  
[]()[]()
#### 等待系统参数值匹配


- 
同步等待指定name系统参数与指定值value匹配，命令格式如下：
  
```bash
param wait name [value] [timeout]
```
  
示例
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/IZst5i8nTNajsG3sWWskrw/zh-cn_image_0000002815738508.png)
  

 
  
[]()[]()
#### 保存persist(可持久化)参数


- 
保存persist(可持久化)参数到工作空间，命令格式如下：
  
```bash
param save
```
  
示例
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/AnzRCs0rRd2U2GWjFljlbA/zh-cn_image_0000002815578538.png)
  

 
  
[]()[]()
#### 系统参数错误码说明

错误码说明
 
错误码详情参考[系统参数](https://gitcode.com/openharmony/docs/blob/master/zh-cn/device-dev/subsystems/subsys-boot-init-sysparam.md#系统参数错误码说明)文档描述
