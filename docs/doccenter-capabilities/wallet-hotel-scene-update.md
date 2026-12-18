[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-hotel-scene-update)

[]()[]()   
# 更新酒店房卡
   
    
当用户更换房间时，更新钱包中的房卡数据，自动同步为新房间号，无需重新开卡。
    
     []()[]()     
#### 交互流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/FazcJ1hvQm2ADRS22zbW7g/zh-cn_image_0000002810525224.png)
    
    
     []()[]()     
#### 服务端开发
     
      
- 用户进入钱包卡详情页面后，钱包服务器向开发者服务器主动触发[酒店房卡检测更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-hotel#酒店房卡检测更新)（每日最多一次）。
      
- 开发者服务器检测到变化，通知钱包服务器进行[酒店房卡数据更新](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-hotel#酒店房卡数据更新)。
