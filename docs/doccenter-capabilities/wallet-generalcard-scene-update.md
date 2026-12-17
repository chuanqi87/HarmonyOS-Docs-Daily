[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-generalcard-scene-update)

[]()[]()   
# 更新通用凭证
   
    
当通用凭证信息发生变更时，如预约时间变更、状态更新等，更新钱包中的凭证数据。
    
     []()[]()     
#### 交互流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/A5ATx1WiQhyu97fqseKmJw/zh-cn_image_0000002821758263.png)
    
    
     []()[]()     
#### 服务端开发
     
      
- 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发[检测更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#检测更新)。
      
- 开发者服务器检测到变化，通知钱包服务器进行[通用凭证数据更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-generalcard#通用凭证数据更新)，钱包服务端给钱包推送更新通知。
