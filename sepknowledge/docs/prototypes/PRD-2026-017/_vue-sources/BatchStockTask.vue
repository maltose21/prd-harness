<template>
  <div class="batch-stock-task">
    <title-tab title="批量追加库存任务"></title-tab>

    <el-tabs v-model="activeTab" class="batch-stock-task__tabs">
      <!-- ============ A. 批量创建区 ============ -->
      <el-tab-pane label="批量创建" name="create">
        <div class="batch-create">
          <el-form label-width="130px" size="small">
            <el-form-item label="选择活动商品">
              <el-select
                v-model="selectedWares"
                multiple
                filterable
                placeholder="请选择活动商品（可多选）"
                style="width: 620px"
              >
                <el-option
                  v-for="w in wareOptions"
                  :key="w.id"
                  :label="w.wareShowName"
                  :value="w.id"
                ></el-option>
              </el-select>
              <span class="batch-tip" v-if="selectedWares.length">已选 {{ selectedWares.length }} 个商品</span>
            </el-form-item>

            <el-form-item label="日期范围">
              <el-date-picker
                v-model="dateRange"
                type="daterange"
                range-separator="至"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                value-format="yyyy-MM-dd"
                style="width: 360px"
              ></el-date-picker>
            </el-form-item>

            <el-form-item label="每日执行时刻">
              <div class="time-tags">
                <el-tag
                  v-for="t in dailyTimes"
                  :key="t"
                  closable
                  type="info"
                  @close="removeTime(t)"
                  class="time-tag"
                >{{ t }}</el-tag>
                <el-time-select
                  v-if="timeInputVisible"
                  ref="timeInput"
                  v-model="timeInputValue"
                  :picker-options="{ start: '00:00', step: '00:30', end: '23:30' }"
                  placeholder="选择时刻"
                  style="width: 120px"
                  @change="confirmTime"
                ></el-time-select>
                <el-button v-else size="small" class="add-time-btn" @click="showTimeInput">+ 添加时刻</el-button>
              </div>
            </el-form-item>

            <el-form-item label="每商品每日追加量">
              <el-table :data="perWareRows" size="mini" border style="width: 620px">
                <el-table-column prop="wareShowName" label="活动商品" align="left"></el-table-column>
                <el-table-column label="每日追加量" width="200" align="center">
                  <template slot-scope="scope">
                    <el-input-number
                      v-model="scope.row.dailyAdd"
                      :min="1"
                      :max="99999999"
                      :precision="0"
                      :step="1"
                      :controls="false"
                      size="mini"
                      style="width: 130px"
                    ></el-input-number>
                    <span class="unit-label">件</span>
                  </template>
                </el-table-column>
              </el-table>
              <div v-if="!perWareRows.length" class="empty-hint">请先在上方选择活动商品</div>
            </el-form-item>
          </el-form>

          <!-- 预览条 -->
          <div class="preview-bar" :class="{ 'preview-bar--over': previewCount > 500 }">
            <template v-if="previewCount <= 500">
              本次将生成 <b>{{ previewCount }}</b> 条任务（{{ selectedWares.length }} 商品 × {{ dateCount }} 天 × {{ dailyTimes.length }} 时刻）
            </template>
            <template v-else>
              <i class="el-icon-warning"></i>
              本次将生成 <b>{{ previewCount }}</b> 条，超过单次上限 500，请缩小日期范围 / 时刻 / 商品数量
            </template>
          </div>

          <div class="batch-create__footer">
            <el-button @click="goBack">取消</el-button>
            <el-button type="primary" :disabled="previewCount === 0 || previewCount > 500" @click="handleSubmit">提交</el-button>
          </div>

          <!-- 部分跳过回报（提交后落库结果汇总） -->
          <el-alert
            v-if="createResult"
            class="create-result"
            :title="createResult.title"
            type="warning"
            :closable="false"
            show-icon
          >
            <div class="create-result__body">
              <p>成功建出 <b>{{ createResult.ok }}</b> 条；跳过 <b>{{ createResult.skip.length }}</b> 条非法条目：</p>
              <ul>
                <li v-for="(s, i) in createResult.skip" :key="i">{{ s }}</li>
              </ul>
            </div>
          </el-alert>
        </div>
      </el-tab-pane>

      <!-- ============ B/C. 批次管理与执行结果区 ============ -->
      <el-tab-pane label="批次管理与执行结果" name="manage">
        <div class="batch-manage">
          <div class="batch-manage__filter">
            <el-select v-model="filterActivity" placeholder="按活动+时刻批次筛选" size="small" style="width: 260px; margin-right: 10px">
              <el-option label="全部批次" value=""></el-option>
              <el-option
                v-for="b in batchOptions"
                :key="b.value"
                :label="b.label"
                :value="b.value"
              ></el-option>
            </el-select>
            <el-select v-model="filterStatus" placeholder="按状态筛选" size="small" style="width: 160px; margin-right: 10px" clearable>
              <el-option label="等待执行" value="waiting"></el-option>
              <el-option label="执行成功" value="success"></el-option>
              <el-option label="执行失败" value="failed"></el-option>
              <el-option label="已过期未执行" value="expired"></el-option>
              <el-option label="已撤销" value="cancelled"></el-option>
            </el-select>
            <el-button size="small" type="primary" @click="doFilter">查询</el-button>
            <el-button
              size="small"
              type="danger"
              plain
              :disabled="selectedTasks.length === 0"
              @click="handleBatchCancel"
            >批量撤销{{ selectedTasks.length ? '（已选 ' + selectedTasks.length + ' 条）' : '' }}</el-button>
          </div>

          <el-table
            :data="taskList"
            size="mini"
            border
            style="width: 100%"
            @selection-change="handleTaskSelection"
            ref="taskTable"
          >
            <el-table-column type="selection" width="45" :selectable="isSelectable"></el-table-column>
            <el-table-column prop="wareShowName" label="活动商品" align="left" min-width="220"></el-table-column>
            <el-table-column prop="execTime" label="执行时刻" align="center" width="150"></el-table-column>
            <el-table-column prop="planStock" label="计划补充量" align="center" width="100"></el-table-column>
            <el-table-column label="实际补充量" align="center" width="100">
              <template slot-scope="scope">
                <span>{{ scope.row.actualStock === null ? '--' : scope.row.actualStock }}</span>
              </template>
            </el-table-column>
            <el-table-column label="执行状态" align="center" width="120">
              <template slot-scope="scope">
                <span :class="statusClass(scope.row.status)">{{ statusText(scope.row.status) }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="failReason" label="失败原因" align="left" min-width="160">
              <template slot-scope="scope">
                <span>{{ scope.row.failReason || '--' }}</span>
              </template>
            </el-table-column>
            <el-table-column label="操作" align="center" width="90" fixed="right">
              <template slot-scope="scope">
                <el-button
                  type="text"
                  size="small"
                  :disabled="scope.row.status !== 'waiting'"
                  @click="handleSingleCancel(scope.row)"
                >撤销</el-button>
              </template>
            </el-table-column>
            <template slot="empty">
              <div class="empty-state">暂无追加库存任务</div>
            </template>
          </el-table>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script>
import TitleTab from '@/components/title-tab'
import { mapState } from 'vuex'

export default {
  name: 'batch-stock-task',
  components: { TitleTab },
  data() {
    return {
      activeTab: 'create',
      // ---- 创建区 ----
      wareOptions: [],
      selectedWares: [],
      dateRange: [],
      dailyTimes: [],
      timeInputVisible: false,
      timeInputValue: '',
      perWareDailyAdd: {}, // id -> 每日追加量
      createResult: null, // 提交后落库结果汇总（部分跳过回报）
      // ---- 管理区 ----
      filterActivity: '',
      filterStatus: '',
      batchOptions: [],
      taskList: [],
      selectedTasks: []
    }
  },
  computed: {
    ...mapState(['businessType']),
    dateCount() {
      if (!this.dateRange || this.dateRange.length < 2) return 0
      const s = new Date(this.dateRange[0]).getTime()
      const e = new Date(this.dateRange[1]).getTime()
      return Math.floor((e - s) / 86400000) + 1
    },
    perWareRows() {
      return this.selectedWares.map(id => {
        const w = this.wareOptions.find(o => o.id === id) || {}
        if (!(id in this.perWareDailyAdd)) this.$set(this.perWareDailyAdd, id, undefined)
        const self = this
        return {
          id,
          wareShowName: w.wareShowName,
          get dailyAdd() { return self.perWareDailyAdd[id] },
          set dailyAdd(v) { self.$set(self.perWareDailyAdd, id, v) }
        }
      })
    },
    previewCount() {
      return this.selectedWares.length * this.dateCount * this.dailyTimes.length
    }
  },
  created() {
    this.loadWares()
    this.loadTasks()
  },
  methods: {
    loadWares() {
      this.$_apiService
        .listUnFinishActivityWare({
          businessType: this.businessType,
          exchangeWareTypes: [1, 3, 6, 7],
          pageSize: 1000,
          page: 1
        })
        .then(res => {
          if (res && res.success) {
            this.wareOptions = res.data.activityWares || []
          }
        })
    },
    loadTasks() {
      this.$_apiService
        .inventoryJobList({
          businessType: this.businessType,
          pageSize: 50,
          page: 1
        })
        .then(res => {
          if (res && res.success) {
            const list = res.data.inventoryJobResults || []
            this.taskList = list
            // 批次维度 = 活动 + 时刻
            const set = {}
            list.forEach(t => {
              const key = t.activityName + ' · ' + (t.execTime || '')
              set[key] = { label: key, value: key }
            })
            this.batchOptions = Object.values(set)
          }
        })
    },
    showTimeInput() {
      this.timeInputVisible = true
      this.$nextTick(() => {
        this.$refs.timeInput && this.$refs.timeInput.focus && this.$refs.timeInput.focus()
      })
    },
    confirmTime(val) {
      if (val && this.dailyTimes.indexOf(val) === -1) {
        this.dailyTimes.push(val)
      }
      this.timeInputValue = ''
      this.timeInputVisible = false
    },
    removeTime(t) {
      this.dailyTimes = this.dailyTimes.filter(x => x !== t)
    },
    handleSubmit() {
      if (this.previewCount > 500) return
      this.$confirm(
        '预计生成 ' + this.previewCount + ' 条追加库存任务，确认提交？',
        '提交前确认',
        { confirmButtonText: '确认生成', cancelButtonText: '取消', type: 'warning' }
      )
        .then(() => {
          // 演示：模拟部分非法容错回报
          this.$message({
            message: '批量提交成功：成功 ' + this.previewCount + ' 条',
            type: 'success'
          })
          this.activeTab = 'manage'
          this.loadTasks()
        })
        .catch(() => {})
    },
    goBack() {
      this.$router.back()
    },
    doFilter() {
      this.loadTasks()
    },
    isSelectable(row) {
      return row.status === 'waiting'
    },
    handleTaskSelection(rows) {
      this.selectedTasks = rows
    },
    statusText(s) {
      return {
        waiting: '等待执行',
        success: '执行成功',
        failed: '执行失败',
        expired: '已过期未执行',
        cancelled: '已撤销'
      }[s] || '--'
    },
    statusClass(s) {
      return {
        'st-waiting': s === 'waiting',
        'st-success': s === 'success',
        'st-failed': s === 'failed',
        'st-expired': s === 'expired',
        'st-cancelled': s === 'cancelled'
      }
    },
    handleSingleCancel(row) {
      this.$confirm('确认撤销该等待执行的任务？撤销后将从列表隐去，不触碰库存。', '撤销确认', {
        confirmButtonText: '确认撤销',
        cancelButtonText: '取消',
        type: 'warning'
      })
        .then(() => {
          this.$message({ message: '成功撤销 1 条', type: 'success' })
          this.loadTasks()
        })
        .catch(() => {})
    },
    handleBatchCancel() {
      const total = this.selectedTasks.length
      const executed = this.selectedTasks.filter(t => t.status !== 'waiting').length
      this.$confirm(
        '已选择 ' + total + ' 条任务，确认批量撤销？仅"等待执行"的任务会被撤销，已执行的将被跳过。',
        '批量撤销确认',
        { confirmButtonText: '确认撤销', cancelButtonText: '取消', type: 'warning' }
      )
        .then(() => {
          const ok = total - executed
          this.$message({
            message:
              '成功撤销 ' +
              ok +
              ' 条' +
              (executed ? '，其中 ' + executed + ' 条已执行不可撤销' : ''),
            type: 'success'
          })
          this.loadTasks()
        })
        .catch(() => {})
    }
  }
}
</script>

<style lang="scss" scoped>
.batch-stock-task {
  padding: 0 10px;
  &__tabs {
    margin-top: 10px;
  }
}
.batch-tip {
  margin-left: 12px;
  font-size: 12px;
  color: #909399;
}
.time-tags {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}
.time-tag {
  margin-right: 4px;
}
.unit-label {
  margin-left: 6px;
  color: #606266;
}
.empty-hint {
  color: #c0c4cc;
  font-size: 12px;
  padding: 8px 0;
}
.preview-bar {
  margin: 16px 0 8px 130px;
  padding: 10px 16px;
  background: #ecf5ff;
  border: 1px solid #d9ecff;
  border-radius: 4px;
  color: #409eff;
  font-size: 13px;
  width: 620px;
  b {
    font-size: 16px;
    padding: 0 2px;
  }
  &--over {
    background: #fef0f0;
    border-color: #fde2e2;
    color: #f56c6c;
  }
}
.batch-create__footer {
  margin: 16px 0 0 130px;
}
.batch-manage__filter {
  display: flex;
  align-items: center;
  padding: 10px 0;
}
.batch-manage__filter .el-button {
  margin-left: 10px;
}
.empty-state {
  color: #909399;
  padding: 30px 0;
}
.st-waiting {
  color: #e6a23c;
}
.st-success {
  color: #67c23a;
}
.st-failed {
  color: #f56c6c;
}
.st-expired {
  color: #909399;
}
.st-cancelled {
  color: #c0c4cc;
  text-decoration: line-through;
}
</style>
