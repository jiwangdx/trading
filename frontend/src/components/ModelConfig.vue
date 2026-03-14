<template>
  <div class="model-config-component">
    <div class="config-section">
      <h4 class="config-title">🤖 AI模型配置</h4>
      <div class="model-config">
        <div class="model-item">
          <div class="model-label">
            <span>快速分析模型</span>
            <el-tooltip content="用于市场分析、新闻分析、基本面分析等" placement="top">
              <el-icon class="help-icon"><InfoFilled /></el-icon>
            </el-tooltip>
          </div>
          <el-select v-model="localQuickModel" size="small" style="width: 100%" filterable @change="onQuickModelChange">
            <el-option
              v-for="model in availableModels"
              :key="`quick-${model.provider}/${model.model_name}`"
              :label="model.model_display_name || model.model_name"
              :value="model.model_name"
            >
              <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px;">
                <span style="flex: 1;">{{ model.model_display_name || model.model_name }}</span>
                <span style="font-size: 12px; color: #909399;">{{ model.provider }}</span>
              </div>
            </el-option>
          </el-select>
        </div>

        <div class="model-item">
          <div class="model-label">
            <span>深度决策模型</span>
            <el-tooltip content="用于研究管理者综合决策、风险管理者最终评估" placement="top">
              <el-icon class="help-icon"><InfoFilled /></el-icon>
            </el-tooltip>
          </div>
          <el-select v-model="localDeepModel" size="small" style="width: 100%" filterable @change="onDeepModelChange">
            <el-option
              v-for="model in availableModels"
              :key="`deep-${model.provider}/${model.model_name}`"
              :label="model.model_display_name || model.model_name"
              :value="model.model_name"
            >
              <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px;">
                <span style="flex: 1;">{{ model.model_display_name || model.model_name }}</span>
                <span style="font-size: 12px; color: #909399;">{{ model.provider }}</span>
              </div>
            </el-option>
          </el-select>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { InfoFilled } from '@element-plus/icons-vue'

interface Props {
  quickAnalysisModel: string
  deepAnalysisModel: string
  availableModels: any[]
}

const props = defineProps<Props>()

const emit = defineEmits<{
  'update:quickAnalysisModel': [value: string]
  'update:deepAnalysisModel': [value: string]
}>()

const localQuickModel = ref(props.quickAnalysisModel)
const localDeepModel = ref(props.deepAnalysisModel)

watch(() => props.quickAnalysisModel, (newVal) => {
  localQuickModel.value = newVal
})

watch(() => props.deepAnalysisModel, (newVal) => {
  localDeepModel.value = newVal
})

const onQuickModelChange = (value: string) => {
  emit('update:quickAnalysisModel', value)
}

const onDeepModelChange = (value: string) => {
  emit('update:deepAnalysisModel', value)
}
</script>

<style lang="scss" scoped>
.model-config-component {
  .config-section {
    margin-bottom: 24px;

    &:last-child {
      margin-bottom: 0;
    }

    .config-title {
      font-size: 14px;
      font-weight: 600;
      color: #1a202c;
      margin: 0 0 12px 0;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .model-config {
      .model-item {
        margin-bottom: 16px;

        &:last-child {
          margin-bottom: 0;
        }

        .model-label {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 8px;
          font-size: 13px;
          color: #374151;

          .help-icon {
            color: #9ca3af;
            cursor: help;
          }
        }
      }
    }
  }
}
</style>
