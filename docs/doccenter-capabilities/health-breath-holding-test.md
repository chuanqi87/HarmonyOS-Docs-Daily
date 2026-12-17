[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-breath-holding-test)

[]()[]()   
# 潜水闭气测试
   
    
潜水闭气测试相关锻炼记录类型如下：
    
     
             
         | 锻炼记录子类型常量         | 描述         | 数据来源       
                   
         | [exerciseSequenceHelper.breathHoldingTest.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-5)         | 潜水闭气测试         | 部分专业手表、手环       
           
    
    
     []()[]()     
#### 关联的统计数据说明
     
字段定义：[exerciseSequenceHelper.breathHoldingTest.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-4)
     
      
               
          | 字段列表          | 描述          | 类型          | 可选/必选        
                      
          | breathHoldingTestFeature          | 潜水闭气测试特征数据          | [BreathHoldingTestFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#breathholdingtestfeature)          | M        
        
          | exerciseHeartRate          | 运动心率统计          | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary)          | O        
             
     
    
    
     []()[]()     
#### 关联的明细数据说明
     
字段定义：[exerciseSequenceHelper.breathHoldingTest.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-4)
     
      
               
          | 字段列表          | 描述          | 类型          | 可选/必选        
                      
          | exerciseHeartRate          | 运动心率详情          | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[]          | O
