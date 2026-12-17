[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-sport-linkage-manage)

[]()[]()   
# 管理运动
   
    
     []()[]()     
#### 场景介绍
     
从6.1.1(24) 版本开始，支持运动管理。
     
运动管理包含运动的配置、开启、暂停、恢复、停止，数据订阅、取消订阅和下发融合数据，以及锻炼记录的读写。
    
    
     []()[]()     
#### 接口说明
     
      
               
          | 接口名          | 描述        
                      
          | [config](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutconfig)(workoutConfig: WorkoutConfig): void          | 运动配置。        
        
          | [start](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutstart)(): StartResult          | 开启运动。        
        
          | [pause](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutpause)(): void          | 暂停运动。        
        
          | [resume](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutresume)(): void          | 恢复运动。        
        
          | [stop](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutstop)(): void          | 停止运动。        
        
          | [onData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutondata)(dataType: undefined, listener: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void          | 订阅所有类型的数据。        
        
          | [offData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutoffdata)(dataType: undefined, listener?: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void          | 取消订阅所有类型的数据。        
        
          | [sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutsenddata)(sampleReal: [SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]): void          | 下发融合数据。        
        
          | [readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata)<T extends ExerciseSequence>(request: exercisesequencereadrequest, callback: Callback<T[]>): void          | 读取最新一条锻炼记录。        
        
          | [saveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoresavedata)(exerciseSequence: ExerciseSequence): void          | 保存锻炼记录。        
             
     
    
    
     []()[]()     
#### 开发前检查
     
      
-        
完成[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)。
      
      
-        
需先通过[用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-add-permissions)接口引导用户授权，用户授权应根据[数据权限总览](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-permission-description)中要求来打开锻炼记录读/写和运动接口控制权限。
      
      
-        
常见问题请参考[Health Service Kit常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-faqs)。
      
     
    
    
     []()[]()     
#### 开发步骤
     
      
-        
导入运动健康服务功能模块。
       
```typescript
import { healthService, healthStore } from '@kit.HealthServiceKit';
```
      
      
-        
配置运动。
       
```typescript
function config() {
  let workoutOptions = {
    linkageType: healthService.workout.LinkageType.ACTIVITY_LINK,
    sportType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE.id,
    activityGoals: [
      {
        type: healthService.workout.TargetType.CALORIE,
        value: 100
      }
    ]
  };
  try {
    healthService.workout.config(workoutOptions);
  } catch (err) {
    // 异常场景处理
  }
}
```
      
      
-        
开启运动。
       
```typescript
function start() {
  try {
    let startResult = healthService.workout.start();
  } catch (err) {
    // 异常场景处理
  }
}
```
      
      
-        
暂停/恢复运动。
       
```typescript
function pause() { // 暂停运动
  try {
    healthService.workout.pause();
  } catch (err) {
    // 异常场景处理
  }
}

function resume() { // 恢复运动
  try {
    healthService.workout.resume();
  } catch (err) {
    // 异常场景处理
  }
}
```
      
      
-        
订阅数据，可以实时获取运动数据，并对获取的运动数据进行处理。
       
```typescript
function onData() {
  const callback = (sampleReals) => {
    // 运动数据回调处理流程
  };

  try {
    healthService.workout.onData(undefined, callback);
  } catch (err) {
    // 异常场景处理
  }
}
```
      
      
-        
下发融合数据（根据需求调整调用时机）。
       
```typescript
function sendData() {
  let sampleReal = {
    dataType: healthStore.healthDataTypes.WORKOUT_REALTIME,
    time: new Date().getTime(),
    fields: {
    }
  };

  try {
    healthService.workout.sendData([sampleReal]);
  } catch(err) {
   // 异常场景处理
  }
}
```
      
      
-        
解订阅数据（根据需求调整调用时机）。
       
```typescript
function offData() {
  const callback = (sampleReals) => {
    // 运动数据回调处理流程
  };

  try {
    healthService.workout.offData(undefined, callback);
  } catch (e) {
    // 异常场景处理
  }
}
```
      
      
-        
保存锻炼记录。
       
```typescript
function saveData() {
  let healthSequence = {
    dataType: healthStore.healthDataTypes.WORKOUT_REALTIME,
    // insertDataSource插入数据源接口返回的DataSourceId
    dataSourceId: 'xxx',
    localDate: '09/26/2023',
    startTime: 1695740400000,  // 2023-9-26 23:00:00
    endTime: 1695769200000,   // 2023-9-27 7:00:00
    timeZone: '+0800',
    modifiedTime: 1695769200000,
    exerciseType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE,
    duration: 1800000,
    summaries: {
    }
  }

  try {
    healthStore.saveData(healthSequence);
  } catch (err) {
    // 异常处理流程
  }
}
```
      
      
-        
读取锻炼记录。
       
```typescript
function readData() {
  const startTime = 1698040800000; // 2023-10-23 14:00:00
  const endTime = 1698042600000; // 2023-10-23 14:30:00

  const sequenceReadRequest = {
    startTime: startTime,
    endTime: endTime,
    exerciseType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE,
    count: 1,
    sortOrder: healthStore.SortOrder.DESC,
    readOptions: {
    }
  };

  const callback = (samplePoints) => {
    // 锻炼记录数据回调处理流程
  };

  try {
    healthStore.readData(sequenceReadRequest, callback);
  } catch (err) {
    // 异常处理流程
  }
}
```
      
      
-        
停止运动。
       
```typescript
function stop() {
  try {
    healthService.workout.stop();
  } catch (err) {
    // 异常场景处理
  }
}
```
