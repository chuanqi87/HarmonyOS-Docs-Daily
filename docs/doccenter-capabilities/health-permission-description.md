[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description)

[]()[]()   
# 开放数据和权限总览
   
    
     []()[]()     
#### 开放数据总览
     
当前提供如下Health Service Kit数据，开发者可申请对应数据权限进行应用开发。开放等级中，![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/QThrxNrwQzWg3HQ0uINRpg/zh-cn_image_0000002838484819.png)表示该数据权限为高阶数据，暂不对个人开发者开放。如需使用，请使用企业账号重新注册并申请权限；![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Eu0XT69dQE6LtMI3YMWUyw/zh-cn_image_0000002810364892.png)表示该数据权限为基础数据，个人及企业开发者均可申请查询/使用。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/yWXpg9ZFTyiQBLN7_2wffA/note_3.0-zh-cn.png)       
       
        
-          
数据及时性体验依赖用户使用方式，若穿戴设备未连接至手机蓝牙、华为运动健康App未设置后台保活等情况下，将无法保证数据及时性体验。开发者需考虑数据及时性体验各类极端情况，综合判断合适的数据使用场景，确保给用户提供的产品/服务的稳定性，保证用户体验。
        
        
-          
相关数据类型对应权限参考[权限说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-permission-description)。
        
       
      
     
     
表1 采样数据
     
      
               
          | 数据子类          | 数据项          | 开放等级          | 数据及时性          | 支持读          | 支持写        
                      
          | [日常活动](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-daily-activities)          | 步数、热量、距离等日常活动数据          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/lmzVaza_Tj6T0L17byNKeg/zh-cn_image_0000002810364892.png)          | 小时级          | Y          | Y        
        
          | [心率](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-heart-rate)          | 动态心率、静息心率、心率变异性          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/BluM1mKhT9uXvSxlTxut8Q/zh-cn_image_0000002838484819.png)          | 小时级          | Y          | Y        
        
          | [血氧](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-blood-oxygen)          | 瞬时血氧饱和度          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/fCyRqJJQTUun63STjQVTEA/zh-cn_image_0000002838484819.png)          | 小时级          | Y          | Y        
        
          | [压力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-stress)          | 压力得分          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/N4jQlkpbTVuWdLZUamO5Bw/zh-cn_image_0000002838484819.png)          | 小时级          | Y          | Y        
        
          | [体温](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-body-temperature)          | 体温、皮肤体温          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/Q8J5pHFeTlOb2PNPEy45Iw/zh-cn_image_0000002838484819.png)          | 分钟级          | Y          | Y        
        
          | [血压](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-blood-pressure)          | 收缩压、舒张压、脉搏等          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/Ew1X-hppSveVSGUTebH2HQ/zh-cn_image_0000002838484819.png)          | 分钟级          | Y          | Y        
        
          | [体重](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-weight)          | 体重、体脂、BMI等          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/vH5mFKOdTZKxQjond8yfbw/zh-cn_image_0000002838484819.png)          | 分钟级          | Y          | Y        
        
          | [身高](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-height)          | 身高          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/p_RxViPwSICZ-HqWDlJ1jw/zh-cn_image_0000002838484819.png)          | 分钟级          | Y          | Y        
        
          | [情绪](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-emotion)          | 情绪数据          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/emT9nsFwStGSgcP6Qsw1lg/zh-cn_image_0000002838484819.png)          | 小时级          | Y          | Y        
             
     
     
表2 健康记录和锻炼记录
     
      
               
          | 数据子类          | 数据项          | 开放等级          | 数据及时性          | 支持读          | 支持写        
                      
          | [睡眠](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-sleeprecord)          | 睡眠分期采样数据、睡眠记录          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/hjlwIMG8TZ2CTcj1ljTylw/zh-cn_image_0000002838484819.png)          | 分钟级          | Y          | Y        
        
          | [生理周期](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-menstrualcycle)          | 月经量、痛经程度、身体状况、心情、皮肤状态、排卵检测结果、阴道斑点          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/M5kAhek6QbSLm8XLXg0Z9w/zh-cn_image_0000002838484819.png)          | 小时级          | Y          | N        
        
          | [锻炼记录数据](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-exercisesequence-summary)          | 跑步、骑行、健走、跳绳、跑步机等运动和健身类型          | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/WFEhj1o0So-Usr8IawEz9Q/zh-cn_image_0000002810364892.png)          | 分钟级          | Y          | Y        
             
     
    
    
     []()[]()     
#### 权限说明
     
运动健康数据读写以及运动联动接口调用需要相应的权限，权限申请参考[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)，数据类型对应权限如下：
     
      
               
          | 数据类型          | Harmony SDK类型常量          | 读权限          | 写权限        
                      
          | 日常活动          | [samplePointHelper.dailyActivities.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-3)          | 日常活动数据（读）          | 日常活动数据（写）        
        
          | 动态心率          | [samplePointHelper.heartRate.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-5)          | 心率数据（读）          | 心率数据（写）        
        
          | 静息心率          | [samplePointHelper.restingHeartRate.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-8)          | 心率数据（读）          | 心率数据（写）        
        
          | 血氧          | [samplePointHelper.bloodOxygenSaturation.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量)          | 血氧数据（读）          | 血氧数据（写）        
        
          | 压力          | [samplePointHelper.stress.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-10)          | 压力数据（读）          | 压力数据（写）        
        
          | 体温          | [samplePointHelper.bodyTemperature.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-2)          | 体温数据（读）          | 体温数据（写）        
        
          | 皮肤体温          | [samplePointHelper.skinTemperature.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-9)          | 体温数据（读）          | 体温数据（写）        
        
          | 血压          | [samplePointHelper.bloodPressure.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-1)          | 血压数据（读）          | 血压数据（写）        
        
          | 身高          | [samplePointHelper.height.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-7)          | 体脂数据（读）          | 体脂数据（写）        
        
          | 体重          | [samplePointHelper.weight.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-11)          | 体脂数据（读）          | 体脂数据（写）        
        
          | 情绪          | [samplePointHelper.emotion.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-4)          | 情绪数据（读）          | 情绪数据（写）        
        
          | 心率变异性          | [samplePointHelper.heartRateVariability.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-samplepointhelper#常量-6)          | 心率数据（读）          | 心率数据（写）        
        
          | 睡眠          |           
[healthSequenceHelper.sleepRecord.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthsequencehelper#常量)
          
[healthSequenceHelper.sleepNapRecord.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthsequencehelper#常量-1)
                   | 睡眠数据（读）          | 睡眠数据（写）        
        
          | 锻炼记录          | [exerciseSequenceHelper.DATA_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量)          |           
锻炼记录概要（读）
          
锻炼记录详情数据（读）
          
锻炼记录位置详情数据（读）
                   |           
锻炼记录概要（写）
          
锻炼记录详情数据（写）
          
锻炼记录位置详情数据（写）
                 
             
     
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/hFZfxuuRRdSjqqp92tpZPQ/note_3.0-zh-cn.png)       
       
        
-          
如需读/写锻炼记录，请申请锻炼记录概要的读/写权限。
        
        
-          
如需读/写锻炼记录且关联对应的详情数据，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据的读/写权限。
        
        
-          
如需读/写锻炼记录且关联的详情数据包含位置详情，则需同时申请锻炼记录概要读/写权限、锻炼记录详情数据读/写、锻炼记录位置详情数据的读/写权限。
