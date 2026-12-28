[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/obtain_authorization-0000002799304157)

[]()[]()  
# 获取服务号授权
 

作为服务商身份，管理商户的服务号，需要先获取商户的授权，否则不具备管理商户服务的资格。新增授权需要先与商户沟通，获取到商户和服务号信息（商户的开发者ID、服务商ID)
 

 
进入菜单“授权管理”，点击“新增授权”。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/SuwPlQcwQQax87GRmZTVRA/zh-cn_image_0000002822313365.png)
 
第一步：服务商从商户侧搜集到相关信息，先填写商户的开发者ID和服务商ID。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/g3rcjSz_QAmt4so5wSchtw/zh-cn_image_0000002793654610.png)
 

- 如果商户还未开通服务号，联系商户先自己先开通服务号（本期暂不支持服务商代理开通服务号）。

- 输入的服务号ID与开发者ID（全数字字符串）必须匹配，否则无法完成授权。

 

- 注意：开发者ID可以到“管理中心”-“基本信息”-“认证信息”-“开发者ID”复制和查看。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/NQ9m-LkgRDyc7YSrhZKiLA/zh-cn_image_0000002822316753.png)
 
第二步：确认输入信息对应的公司名称和服务商名称是否正确，点击下一步。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/k1WiUjuiRsaFkKNNaWQdLA/zh-cn_image_0000002822438279.png)
 
第三步：选择权限集（本期暂只支持勾选所有权限集，请勾选所有权限）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/hJUDGd3UTG2o1Vjbwg2ihg/zh-cn_image_0000002793639564.png)
 
第四步：生成授权链接。生成成功可复制授权链接发给商户进行授权，如果生成失败，请检查参数或重新操作。
 
注意：授权链接有效期为7天，如果过期需要重新生成才能正常授权，链接有效期可以在“授权链接管理”中查看。
 

 
第五步：获取商户授权。
 
1、将授权链接发给商户确认授权，需要对应开发者账号登录才能确认授权，否则会报错。
 
2、商户将服务商的开发者账号加入商户自己的团队账号，商户的具体操作参见：[管理团队账号与成员账号](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/team-0000002476725124)。
