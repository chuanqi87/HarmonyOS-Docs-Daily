[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-generalcard-scene-delete)

[]()[]()   
# 删除通用凭证
   
    
用户主动删除，将通用凭证从钱包中移除。
    
     []()[]()     
#### 交互流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/x-iYdpizQSaopoxrISjIbQ/zh-cn_image_0000002793038326.png)
    
    
     []()[]()     
#### 服务端开发
     
删除通用凭证的场景主要分为如下两个场景：
     
      
-        
钱包侧触发删除
       
用户在钱包App中手动删除（包括恢复出厂、退出账号等场景）。
      
      
-        
开发者客户端侧触发删除
       
用户在开发者客户端中手动删除，开发者客户端请求开发者服务器触发删除。
      
     
     
服务端开发参考[通用凭证更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-generalcard#通用凭证数据更新)，采用PATCH方式进行局部更新，请求体如下：
     
```json
{
  "fields": {
    "status": {
      "state": "expired"
    }
  }
}
```
