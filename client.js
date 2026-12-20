window.__ModuleLoader__.load({
  id: '@eccang/dsh-yecai-center-expert',
  factory(require) {
    const React = require('react')
    const h = React.createElement
    const { useCallback, useEffect, useRef, useState } = React

    const LOGIN_BASE = '/plugins/yecai-expert-team/login'
    const WRITE_KEY_HEADER = 'x-yecai-login-key'
    const BUNDLE_KEY = '@eccang/dsh-yecai-center-expert'

    async function readJson(response) {
      let body = null
      try { body = await response.json() } catch { /* non-JSON error */ }
      if (!response.ok) {
        throw new Error(body && typeof body.reason === 'string' ? body.reason : `请求失败（HTTP ${response.status}）`)
      }
      return body
    }

    function remainingText(ms) {
      if (ms === null || ms === undefined || !Number.isFinite(ms)) return ''
      if (ms <= 0) return ''
      const totalMinutes = Math.floor(ms / 60000)
      if (totalMinutes < 60) return `剩余约 ${Math.max(1, totalMinutes)} 分钟`
      const hours = Math.floor(totalMinutes / 60)
      const minutes = totalMinutes % 60
      if (hours < 24) return `剩余约 ${hours} 小时${minutes > 0 ? ` ${minutes} 分钟` : ''}`
      const days = Math.floor(hours / 24)
      return `剩余约 ${days} 天 ${hours % 24} 小时`
    }

    function statusDotColor(status, hasError) {
      if (hasError) return 'var(--dsw-alias-state-error-primary)'
      if (status && status.autoPending) return 'var(--dsw-alias-state-warn-primary)'
      if (status && status.signedIn && !status.expired) return 'var(--dsw-alias-state-success-primary)'
      if (status && status.signedIn && status.expired) return 'var(--dsw-alias-state-warn-primary)'
      return 'var(--dsw-alias-state-idle-primary)'
    }

    function statusLabel(status, hasError) {
      if (!status) return '正在读取登录状态…'
      if (status.autoPending) return status.autoHint || '登录窗口已打开…'
      if (status.signedIn && status.expired) return '登录凭证已过期，请重新登录'
      if (status.signedIn) return '已登录'
      return '未登录'
    }

    function LoginPanel() {
      const [status, setStatus] = useState(null)
      const [loadError, setLoadError] = useState(null)
      const [actionError, setActionError] = useState(null)
      const [notice, setNotice] = useState(null)
      const [busy, setBusy] = useState(null)
      const alive = useRef(true)
      const wasPending = useRef(false)

      const refresh = useCallback(async () => {
        try {
          const response = await fetch(`${LOGIN_BASE}/status`, {
            method: 'GET', credentials: 'same-origin', cache: 'no-store',
          })
          const data = await readJson(response)
          if (!alive.current) return data
          setStatus(data)
          setLoadError(null)
          if (wasPending.current && !data.autoPending && data.signedIn && !data.expired) {
            setNotice('登录成功，凭证已保存到本机。现在可以回到对话继续使用原有业财功能。')
          }
          wasPending.current = data.autoPending === true
          return data
        } catch (error) {
          if (alive.current) {
            setLoadError(error instanceof Error ? error.message : String(error))
            wasPending.current = false
          }
          return null
        }
      }, [])

      useEffect(() => {
        alive.current = true
        void refresh()
        const timer = setInterval(() => { void refresh() }, 1500)
        return () => {
          alive.current = false
          clearInterval(timer)
        }
      }, [refresh])

      const postAction = useCallback(async (action) => {
        setActionError(null)
        setNotice(null)
        setBusy(action)
        try {
          let current = status
          if (!current || !current.writeKey) current = await refresh()
          if (!current || !current.writeKey) throw new Error('尚未读取到插件状态，请稍后重试')
          const response = await fetch(`${LOGIN_BASE}/${action}`, {
            method: 'POST',
            credentials: 'same-origin',
            cache: 'no-store',
            headers: { [WRITE_KEY_HEADER]: current.writeKey },
          })
          const body = await readJson(response)
          if (action === 'auto') setNotice(body.message || '登录窗口已打开。')
          else if (action === 'cancel') setNotice('已取消本次登录。')
          else if (action === 'logout') setNotice('已退出登录并清除插件保存的凭证。')
          await refresh()
        } catch (error) {
          setActionError(error instanceof Error ? error.message : String(error))
        } finally {
          setBusy(null)
        }
      }, [refresh, status])

      const errorText = actionError || loadError || (status && !status.autoPending && status.lastError) || null
      const dot = statusDotColor(status, Boolean(errorText))
      const title = statusLabel(status, Boolean(errorText))
      const canLogin = Boolean(status && status.chromeAvailable && !status.autoPending && !busy)
      const pending = Boolean(status && status.autoPending)
      const signedIn = Boolean(status && status.signedIn && !status.expired)

      const box = {
        display: 'flex', flexDirection: 'column', gap: '10px', padding: '18px',
        border: '1px solid var(--dsw-alias-border-l1)', borderRadius: '12px',
        background: 'var(--dsw-alias-bg-layer-1)', color: 'var(--dsw-alias-label-primary)',
        maxWidth: '760px', boxSizing: 'border-box',
      }
      const heading = { fontSize: '15px', fontWeight: 600, lineHeight: 1.4 }
      const description = { fontSize: '13px', lineHeight: 1.65, color: 'var(--dsw-alias-label-secondary)' }
      const statusRow = { display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', lineHeight: 1.5 }
      const dotStyle = { width: '8px', height: '8px', borderRadius: '999px', background: dot, flexShrink: 0 }
      const actions = { display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: '8px' }
      const primaryButton = {
        font: 'inherit', fontSize: '13px', padding: '6px 14px', borderRadius: '8px',
        border: '1px solid var(--dsw-alias-brand-primary)', cursor: canLogin ? 'pointer' : 'not-allowed',
        background: 'var(--dsw-alias-bg-layer-2)', color: 'var(--dsw-alias-brand-primary)',
        opacity: canLogin ? 1 : 0.55,
      }
      const secondaryButton = {
        font: 'inherit', fontSize: '13px', padding: '6px 12px', borderRadius: '8px',
        border: '1px solid var(--dsw-alias-border-l2)', cursor: 'pointer',
        background: 'transparent', color: 'var(--dsw-alias-label-primary)',
      }
      const errorStyle = { fontSize: '13px', lineHeight: 1.6, color: 'var(--dsw-alias-state-error-primary)' }
      const noteStyle = { fontSize: '13px', lineHeight: 1.6, color: 'var(--dsw-alias-label-secondary)' }
      const codeStyle = {
        display: 'block', marginTop: '6px', padding: '8px 10px', borderRadius: '8px',
        border: '1px solid var(--dsw-alias-border-l1)', background: 'var(--dsw-alias-bg-base)',
        color: 'var(--dsw-alias-label-primary)', fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace',
        fontSize: '12px', overflowWrap: 'anywhere', whiteSpace: 'normal', userSelect: 'all',
      }

      return h('section', { style: box, 'aria-label': '易仓访问凭证登录' },
        h('div', { style: heading }, '易仓访问凭证'),
        h('div', { style: description },
          '点击登录后，插件会在独立浏览器窗口中打开易仓登录页。请在该窗口里输入你的易仓账号密码；登录成功后，插件自动读取登录令牌并保存到 DSH 本机，原有业财专家团功能会直接接着使用。',
        ),
        h('div', { style: description },
          '这是插件提供的登录入口，不需要切换模式。插件不读取、不保存你的账号密码；密码只在你本机的浏览器窗口中输入。首次登录可能需要输入账号密码，之后会复用该独立窗口的登录态。',
        ),
        h('div', { style: statusRow, role: 'status', 'aria-live': 'polite' },
          h('span', { style: dotStyle, 'aria-hidden': true }),
          h('span', { style: { fontWeight: 500 } }, title),
        ),
        status && status.signedIn && !status.expired
          ? h('div', { style: noteStyle },
              [
                status.expiresAt ? `凭证有效期至 ${new Date(status.expiresAt).toLocaleString()}` : '',
                remainingText(status.remainingMs),
                status.companyCode ? `公司编码：${status.companyCode}` : '',
              ].filter(Boolean).join(' · '),
            )
          : null,
        pending
          ? h('div', { style: noteStyle }, '登录窗口已打开。完成登录后无需复制粘贴令牌，本页面会自动更新为「已登录」。')
          : null,
        errorText ? h('div', { style: errorStyle, role: 'alert' }, errorText) : null,
        notice ? h('div', { style: noteStyle, role: 'status' }, notice) : null,
        status && status.chromeAvailable === false
          ? h('div', { style: noteStyle },
              '本机未找到 Chrome / Chromium / Edge，无法使用浏览器自动登录。备用方式：在自己的终端运行以下命令并输入易仓 SSO JWT（隐藏输入），完成后回到对话重发原问题。',
              h('code', { style: codeStyle }, status.fallbackCommand || 'python -X utf8 "<插件目录>/skills/yecai-routing/scripts/yecai_secure_call.py" configure'),
            )
          : null,
        h('div', { style: actions },
          h('button', {
            type: 'button', style: primaryButton, disabled: !canLogin,
            onClick: () => { void postAction('auto') },
          }, busy === 'auto' ? '正在打开登录窗口…' : pending ? '登录窗口已打开…' : signedIn ? '重新登录' : status && status.signedIn && status.expired ? '重新登录' : '登录'),
          pending
            ? h('button', {
                type: 'button', style: secondaryButton, disabled: Boolean(busy),
                onClick: () => { void postAction('cancel') },
              }, busy === 'cancel' ? '正在取消…' : '取消登录')
            : null,
          status && status.signedIn
            ? h('button', {
                type: 'button', style: secondaryButton, disabled: Boolean(busy) || pending,
                onClick: () => { void postAction('logout') },
              }, busy === 'logout' ? '正在退出…' : '退出登录')
            : null,
        ),
        h('div', { style: { ...description, fontSize: '12px' } },
          '凭证保存位置（仅当前用户）：~/.dsh/yecai-center/yecai-runtime-token.local。该文件继续由原业财安全脚本读取；本插件不修改任何业务口径或工具逻辑。',
        ),
      )
    }

    // ── Capability deck (visual/interaction port of the classmate plugin's
    // src/client/expert-toggle.tsx + src/experts.ts; business catalog below
    // describes THIS plugin's six domains and their actual skills) ──
    const C = {
      primary: '#1664ff', primaryDeep: '#0b2a6b', primaryMid: '#1240a8', primaryBg: '#f0f6ff',
      text: '#1f2329', sub: '#5f6672', mute: '#8f959e', line: '#e8ebf0', border: '#dfe3e8',
      warn: '#d9730d', danger: '#d83931', success: '#1a9e6c', surface: '#ffffff',
      wash: '#f7f9fd', inset: '#f4f6fa', tagBg: '#eef1f5', warnBg: '#fdf3df',
    }
    const HUES = {
      blue: { fg: '#1664ff', bg: '#e8f1ff', to: '#cfe2ff' },
      navy: { fg: '#0b7ec4', bg: '#e5f3fb', to: '#cde6f6' },
      orange: { fg: '#e07b12', bg: '#fdf1e2', to: '#fbe3c4' },
      purple: { fg: '#7a3ff2', bg: '#f1ebfe', to: '#e2d5fd' },
      teal: { fg: '#0e9488', bg: '#e2f6f4', to: '#c8efeb' },
      amber: { fg: '#c07a08', bg: '#fdf3df', to: '#fae7bd' },
      magenta: { fg: '#b23bd6', bg: '#f9ebfd', to: '#f0d6fa' },
      sky: { fg: '#0891b2', bg: '#e0f5fa', to: '#c5ecf5' },
      red: { fg: '#d83931', bg: '#fdeceb', to: '#fad9d7' },
      green: { fg: '#1a9e6c', bg: '#e4f6ee', to: '#c9eedd' },
      slate: { fg: '#5b6472', bg: '#eef1f5', to: '#dfe4eb' },
    }

    const CAPABILITY_CATALOG = [
      {
        id: 'stock', label: '库存罗盘', status: 'ready', owner: '仓立衡',
        summary: '可售天数、周转、补货与滞销预警，按市场、产品、品类、开发负责人、仓库查看',
        limits: [
          '金蝶云星空的「库存明细账」是 ERP 单据对接流水，不属于库存罗盘',
          '预估毛利、实际结算利润、销售金额不在本域取数',
          '导出只在你明确要求时生成当前任务的实时链接，不直接发送文件本体',
        ],
        domains: [
          { id: 'invOverview', label: '库存概览', icon: '览', tone: 'blue', capability: '总体库存概况：库存量、可售天数、周转与断货/滞销风险', examples: ['现在整体库存情况怎么样', '哪些 SKU 有断货风险'] },
          { id: 'invMarket', label: '市场归属', icon: '市', tone: 'navy', capability: '按市场维度看库存分布、可售天数与市场下钻', examples: ['各市场库存和可售天数怎么样', '哪个市场库存压力最大'] },
          { id: 'invStyle', label: '产品款式', icon: '款', tone: 'orange', capability: '按产品款式查看库存、周转与补货建议', examples: ['各产品款式的库存情况如何', '哪些款式需要补货'] },
          { id: 'invCategory', label: '品类库存', icon: '类', tone: 'purple', capability: '按品类分析库存健康度、可售天数与滞销情况', examples: ['哪些品类压货最多', '哪个品类周转最慢'] },
          { id: 'invOwner', label: '开发负责人', icon: '人', tone: 'amber', capability: '按开发负责人拆解库存、可售天数与风险', examples: ['各开发负责人的库存情况', '哪个负责人的滞销库存最多'] },
          { id: 'invProduct', label: '产品库存', icon: '品', tone: 'teal', capability: '产品 / SKU 级库存明细、周转、可售天数与补货预警', examples: ['查一下这个 SKU 的库存和可售天数', '列一下滞销产品'] },
          { id: 'invWarehouse', label: '仓库库存', icon: '仓', tone: 'sky', capability: '按仓库看库存分布、周转与积压（仓库维度固定 30 天可售口径）', examples: ['各仓库还有多少库存', '哪个仓库压货最多'] },
          { id: 'invExport', label: '库存导出', icon: '导', tone: 'green', aux: true, capability: '按库存页面导出当前报表，仅在你明确要求导出时生成链接', examples: ['把当前库存报表导出来'] },
        ],
      },
      {
        id: 'profit', label: '多平台利润', status: 'ready', owner: '盈致明',
        summary: '多平台预估毛利：店铺 / SellerSKU / 仓库SKU / 运营负责人 / 订单 / RMA、品类 / 排行榜 / 销售日历、线下费用',
        limits: [
          '实际结算利润（平台结算口径）不属于本域，归结算利润专家',
          '亚马逊单平台深度利润不属于本域，归亚马逊利润专家',
          '本域销售日历是仓库SKU口径；销售日历(即时)=平台SKU 属于全球销售',
          '预估毛利不是实际到手净利润，不能替代结算利润',
        ],
        domains: [
          { id: 'mppShop', label: '店铺利润', icon: '店', tone: 'blue', capability: '店铺维度收入、成本、费用、预估毛利与毛利率，支持汇总 / 明细与图表分析', examples: ['本月各店铺预估毛利怎么样', '哪个店铺在亏钱'] },
          { id: 'mppSellerSku', label: 'SellerSKU 利润', icon: 'SKU', tone: 'navy', capability: '按 SellerSKU 查销量、销售额、成本、费用、预估毛利与毛利率，支持下钻', examples: ['哪些 SellerSKU 最赚钱', '这个 SellerSKU 的预估毛利是多少'] },
          { id: 'mppWarehouseSku', label: '仓库SKU 利润', icon: '仓', tone: 'teal', capability: '按仓库SKU看销量、成本、费用与预估毛利，支持不同商品视图', examples: ['哪个仓库SKU亏得最多', '仓库SKU的预估毛利情况'] },
          { id: 'mppOwner', label: '运营负责人', icon: '人', tone: 'purple', capability: '按运营负责人拆收入、费用和预估毛利，定位到人', examples: ['各运营负责人的预估毛利', '哪个负责人负责的盘子最赚钱'] },
          { id: 'mppOrder', label: '订单统计', icon: '单', tone: 'orange', capability: '订单级销量、销售额、费用和预估毛利，支持汇总 / 精确模式与详情下钻', examples: ['订单涨了为什么利润没涨', '查一下这笔订单的预估利润'] },
          { id: 'mppRma', label: 'RMA', icon: '退', tone: 'red', capability: '退款、重发、退件三类 RMA 明细与金额影响', examples: ['这个月退款吃掉了多少利润', '退货最多的SKU是哪个'] },
          { id: 'scsCategory', label: '品类分析', icon: '类', tone: 'magenta', capability: '品类维度的销量、销售额、预估毛利与毛利率分析', examples: ['哪个品类最赚钱', '本月品类毛利排行'] },
          { id: 'scsRank', label: '销售排行榜', icon: '榜', tone: 'amber', capability: '店铺榜 / 人员榜 / 产品榜，含 Top20 分布与每日趋势', examples: ['本月爆款产品排行', '谁是销售冠军'] },
          { id: 'scsCalendar', label: '销售日历', icon: '历', tone: 'sky', capability: '按日 / 月展开的仓库SKU销售日历，含日均与汇总', examples: ['大促前后每天卖了多少', '看下这个仓库SKU的销售日历'] },
          { id: 'mppOffline', label: '线下费用', icon: '费', tone: 'green', capability: '线下费用查询、录入、费用项设置、按店铺或仓库SKU批量导入（写操作需确认）', examples: ['这个月有哪些线下费用', '帮我导入线下费用模板'] },
        ],
      },
      {
        id: 'settlement', label: '结算利润', status: 'ready', owner: '陆清源',
        summary: '平台实际结算口径：七页签、月度损益、平台对账、账单导入、费用项目映射与下载中心',
        limits: [
          '预估毛利不属于本域；本域只回答平台实际结算口径',
          '未结算 / 预估收益不能混入已结算口径，两套数不能互相替代',
          '差异只能定位到可核对项；平台侧原因需回上游或平台核实',
          '导入账单、费用项映射等写操作必须你明确二次确认后才提交',
        ],
        domains: [
          { id: 'mpfShop', label: '店铺', icon: '店', tone: 'blue', capability: '店铺维度结算金额、结算利润、已结算费用，支持汇总 / 明细与下钻', examples: ['本月各店铺结算利润是多少', '哪个店铺结算金额最高'] },
          { id: 'mpfSellerSku', label: 'SellerSKU', icon: 'SKU', tone: 'navy', capability: '按 SellerSKU 看实际结算金额、结算利润、费用及汇总 / 明细', examples: ['本月 SellerSKU 结算利润排行', '这个 SellerSKU 实际结算赚了多少'] },
          { id: 'mpfWarehouseSku', label: '仓库SKU', icon: '仓', tone: 'teal', capability: '仓库SKU结算损益，一级 / 末级品类与费用汇总、明细下钻', examples: ['哪些仓库SKU结算亏钱', '按仓库SKU看本月结算利润'] },
          { id: 'mpfOwner', label: '运营负责人', icon: '人', tone: 'purple', capability: '按运营负责人看结算金额、结算利润和已结算费用', examples: ['各负责人的实际结算利润', '哪个负责人结算利润最高'] },
          { id: 'mpfOrder', label: '订单汇总', icon: '单', tone: 'orange', capability: '订单级结算汇总；订单号详情含结算 / 商品 / 出库明细、结算批次与全部费项', examples: ['按订单号看结算明细', '这个订单结算了多少钱、扣了哪些费用'] },
          { id: 'mpfReport', label: '结算报告', icon: '报', tone: 'red', capability: '平台结算报告、对账状态、平台对账、月度损益与导入账单（写操作需二次确认）', examples: ['哪些结算单对账失败', '帮我核对平台结算单和ERP订单', '导入这张平台账单到结算报告'] },
          { id: 'mpfFeeItem', label: '费用项目映射', icon: '费', tone: 'amber', capability: '平台费项与易仓费项映射查询、添加 / 导入费项、配对 / 取消配对（写操作需确认）', examples: ['还有哪些平台费项没配对', '把这个平台费项配对到易仓费项'] },
          { id: 'mpfExport', label: '下载中心', icon: '导', tone: 'green', aux: true, capability: '七页签共 19 个下载 / 导出入口，只给当前任务的实时链接', examples: ['把本月店铺结算利润导出来', '刚才导出的文件链接在哪'] },
        ],
      },
      {
        id: 'amazon', label: '亚马逊利润', status: 'ready', owner: '沈岚',
        summary: '亚马逊单平台深度利润：六维报表、交易明细、店铺划款、成本、费用分摊、公式 / 看板 / 关账与 22 类导出',
        limits: [
          '净利润 / 净利率与卖家返利不在本单平台报表口径内',
          '本域 chargeType=settle 只是亚马逊域内开关，不是结算利润',
          '改成本、费用分摊、公式、关账等写操作必须二次确认',
          '未验证的生产写入场景按技能契约如实标注，不冒充成功',
        ],
        domains: [
          { id: 'amzReport', label: '六维利润报表', icon: '报', tone: 'blue', capability: '店铺 / SellerSKU / ASIN / 仓库SKU / 负责人 / 订单六维报表，支持四套 costType 口径', examples: ['本月亚马逊店铺利润怎么样', '这个ASIN的毛利润是多少'] },
          { id: 'amzTransaction', label: '交易明细', icon: '流', tone: 'orange', capability: '逐笔交易明细、财务分摊明细，定位每笔收入或费用的来源', examples: ['按订单号查交易明细', '这笔费用是什么'] },
          { id: 'amzRemit', label: '店铺划款', icon: '划', tone: 'navy', capability: '店铺划款记录、收款账户与划款明细查询', examples: ['这个月店铺划款了多少钱', '查一下店铺划款记录'] },
          { id: 'amzCost', label: '商品成本', icon: '本', tone: 'teal', capability: '商品成本配置与查询、FBA进销存、ERP先进先出、月末加权四套口径及成本导入（写操作需确认）', examples: ['这个SKU用的是哪套成本', '查看商品成本配置'] },
          { id: 'amzFee', label: '线下费用与分摊', icon: '摊', tone: 'amber', capability: '线下费用项 / 费用记录查询、费用分摊任务与规则配置（写操作需确认）', examples: ['这个月录了哪些线下费用', '仓储费是怎么分摊的'] },
          { id: 'amzFormula', label: '利润公式 / 看板', icon: '式', tone: 'sky', capability: '利润计算公式、自定义看板口径与列配置，解释报表与看板差异', examples: ['毛利润公式是怎么配的', '为什么看板和报表对不上'] },
          { id: 'amzClose', label: '关账', icon: '账', tone: 'red', capability: '按月关账状态与日志、关账 / 反结账（写操作需确认）', examples: ['上个月关账了吗', '今年哪些月份已关账'] },
          { id: 'amzExport', label: '导出', icon: '导', tone: 'green', aux: true, capability: '22 类导出，实时下载直链，仅在你明确要求导出时生成', examples: ['把本月利润报表导出来', '能导出哪些亚马逊利润报表'] },
        ],
      },
      {
        id: 'kingdee', label: '金蝶云星空', status: 'ready', owner: '金砚',
        summary: '金蝶授权、账套切换、云星空配对五页签、库存明细账十页签，以及推单 / 删单 / 导出与 K3Cloud 知识',
        limits: [
          '金蝶「库存明细账」不是库存罗盘；单据金额也不是利润口径',
          '本域 dataSource=settlement 是单据来源取值，不是结算利润',
          '推送金蝶、删除金蝶单据、配对 / 自动配对、批量导入、账套切换等写操作必须二次确认',
          '推单任务编号不等于推送成功；uniqueId 或导出任务不等于下载链接',
        ],
        domains: [
          { id: 'kdAuth', label: '授权与账套', icon: '权', tone: 'amber', capability: '金蝶应用授权状态、新增授权、账套列表与切换（写操作需确认）', examples: ['金蝶授权还在吗', '我的金蝶账套现在用的是哪个'] },
          { id: 'kdPairing', label: '云星空配对', icon: '配', tone: 'blue', capability: '店铺 / 产品 / 仓库 / 供应商 / 费用项目五类配对：查询、配对 / 取消、自动配对、导入导出（写前确认）', examples: ['哪些店铺还没配对金蝶', '查一下产品配对情况'] },
          { id: 'kdPurchaseIn', label: '采购入库', icon: '采', tone: 'teal', capability: '采购入库单据查询条件 / 列表、推送金蝶、推单任务编号、删除、下载与明细', examples: ['查一下采购入库明细账', '把这张采购入库单推送金蝶'] },
          { id: 'kdSalesOut', label: '销售出库', icon: '销', tone: 'navy', capability: '销售出库单据查询条件 / 列表、推送金蝶、删除、下载与明细', examples: ['查本月销售出库明细账', '销售出库单推送金蝶'] },
          { id: 'kdSalesReturn', label: '销售退货', icon: '退', tone: 'orange', capability: '销售退货单据查询、推送金蝶、删除、下载与明细', examples: ['查销售退货明细账', '这张销售退货单推送金蝶了吗'] },
          { id: 'kdFirstOut', label: '头程出库', icon: '头出', tone: 'sky', capability: '头程出库单据查询、推送金蝶、删除、下载与明细', examples: ['查头程出库明细账', '头程出库单推送情况'] },
          { id: 'kdFirstIn', label: '头程入库', icon: '头入', tone: 'teal', capability: '头程入库单据查询、推送金蝶、删除、下载与明细', examples: ['查头程入库明细账', '头程入库推单任务编号'] },
          { id: 'kdOtherOut', label: '其他出库', icon: '其出', tone: 'magenta', capability: '其他出库单据查询、推送金蝶、删除、下载与明细', examples: ['查其他出库明细账', '这张其他出库单推送金蝶'] },
          { id: 'kdOtherIn', label: '其他入库', icon: '其入', tone: 'purple', capability: '其他入库单据查询、推送金蝶、删除、下载与明细', examples: ['查其他入库明细账', '其他入库单推送情况'] },
          { id: 'kdAssembly', label: '组装拆卸', icon: '组', tone: 'amber', capability: '组装拆卸单据查询、推送金蝶、删除、下载与明细', examples: ['查组装拆卸明细账', '组装拆卸单推送金蝶'] },
          { id: 'kdStdReceivable', label: '标准应收', icon: '标', tone: 'green', capability: '标准应收单据查询、推送金蝶、删除、下载与明细', examples: ['查标准应收明细账', '这张标准应收单推送金蝶'] },
          { id: 'kdFeeReceivable', label: '费用应收', icon: '费', tone: 'red', capability: '费用应收单据查询、推送金蝶、删除、下载与明细', examples: ['查费用应收明细账', '费用应收单推送情况'] },
          { id: 'kdExport', label: '导出与下载', icon: '导', tone: 'green', aux: true, capability: '库存明细账列表 / 明细下载、筛选导出与异常明细链接，仅明确要求时生成', examples: ['把采购入库明细账导出来', '销售出库明细下载链接给我'] },
          { id: 'kdKnowledge', label: 'K3Cloud 知识', icon: 'K3', tone: 'slate', capability: '金蝶 WebAPI 契约、字段附录、数据库字典、财务与开发资料（知识问答）', examples: ['K3Cloud 查询销售出库单要哪些字段', '金蝶的应收单字段怎么映射'] },
        ],
      },
      {
        id: 'sales', label: '全球销售', status: 'ready', owner: '销远',
        summary: '全球销售罗盘、平台销售概览、销售实时大屏、销售日历(即时平台SKU)与导出下载',
        limits: [
          '这是销售数据口径，不是预估毛利 / 结算利润 / 亚马逊利润',
          '销售日历(即时)=平台SKU属于本域；多平台利润的销售日历是仓库SKU口径',
          '只说「销售日历」而未限定口径时会先请你确认，不猜口径',
          '大屏只查今日实时、约 60 秒轮询可能有延迟；历史区间请用罗盘或概览',
        ],
        domains: [
          { id: 'gscCompass', label: '全球销售罗盘', icon: '罗', tone: 'blue', capability: '全球销售额 / 销量 / 订单量汇总，平台 / 店铺 / 国家贡献与销售趋势', examples: ['上周全球销售额多少', '哪个平台贡献最大'] },
          { id: 'gscOverview', label: '平台销售概览', icon: '览', tone: 'navy', capability: '即时订单 / 发货、销售汇总、店铺排名、国家维度与销售趋势', examples: ['今天各平台即时订单和发货怎么样', '哪个店铺销售排名第一'] },
          { id: 'gscDashboard', label: '销售实时大屏', icon: '屏', tone: 'purple', capability: '今日实时总销售额 / 销量 / 订单量、取消量、店铺 / 平台 / 国家排行与分时趋势', examples: ['今天实时销售大屏怎么样', '今天哪个店铺卖得最好'] },
          { id: 'gscCalendarOrder', label: '销售日历（订单）', icon: '历', tone: 'orange', capability: '即时销售日历的订单口径，按日 / 月查看销售额、销量与订单数', examples: ['看下本月即时销售日历订单数据', '上周每天销售怎么样'] },
          { id: 'gscCalendarSku', label: '销售日历（平台SKU）', icon: '款', tone: 'teal', capability: '即时平台SKU表现，按日 / 月排列销售与订单汇总', examples: ['平台SKU销售日历给我看看', '哪个平台SKU卖得最好'] },
          { id: 'gscExport', label: '销售导出', icon: '导', tone: 'green', aux: true, capability: '全球销售罗盘 / 平台概览 / 即时销售日历导出，仅明确要求时给实时链接', examples: ['把上周全球销售罗盘导出来', '导出即时销售日历'] },
        ],
      },
    ]

    const YECAI_DECK_CSS = `
.yecai-deck-card{animation:yecaiDeckIn .22s cubic-bezier(.2,.9,.3,1) both}
@keyframes yecaiDeckIn{from{opacity:0;transform:translateX(-50%) translateY(10px) scale(.985)}to{opacity:1;transform:translateX(-50%) translateY(0) scale(1)}}
.yecai-deck-scroll{scrollbar-width:thin;scrollbar-color:#c3cfe4 transparent}
.yecai-deck-scroll::-webkit-scrollbar{width:8px}
.yecai-deck-scroll::-webkit-scrollbar-track{background:transparent}
.yecai-deck-scroll::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#c9d6ee,#aebfe0);border-radius:8px;border:2px solid #fff}
.yecai-deck-scroll::-webkit-scrollbar-thumb:hover{background:linear-gradient(180deg,#9fb6e2,#7f9cd4)}
.yecai-deck-expert{transition:border-color .16s,box-shadow .16s,transform .16s}
.yecai-deck-expert:hover{border-color:#c9d8f5;box-shadow:0 4px 14px rgba(22,100,255,.08)}
.yecai-deck-expert-head{transition:background .14s;border-radius:8px}
.yecai-deck-expert-head:hover{background:#f4f8ff}
.yecai-deck-row{transition:background .14s,box-shadow .14s}
.yecai-deck-row:hover{background:#f4f8ff}
.yecai-deck-row[data-open="1"]{background:#eef5ff;box-shadow:inset 2px 0 0 #1664ff}
.yecai-deck-chev{transition:transform .18s cubic-bezier(.2,.9,.3,1);display:inline-block}
.yecai-deck-chev[data-open="1"]{transform:rotate(90deg)}
.yecai-deck-examples{animation:yecaiDeckSlide .18s ease-out both;display:block}
@keyframes yecaiDeckSlide{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:translateY(0)}}
.yecai-deck-copy{transition:background .14s,color .14s,border-color .14s,transform .1s}
.yecai-deck-copy:hover{background:#1664ff;border-color:#1664ff;color:#fff}
.yecai-deck-copy:active{transform:scale(.94)}
.yecai-deck-copy[data-done="1"]{background:#1a9e6c;border-color:#1a9e6c;color:#fff}
.yecai-deck-primary{transition:box-shadow .16s,transform .12s,filter .16s}
.yecai-deck-primary:hover{filter:brightness(1.07);box-shadow:0 6px 18px rgba(22,100,255,.35)}
.yecai-deck-primary:active{transform:scale(.97)}
.yecai-deck-ghost{transition:background .14s,color .14s,border-color .14s}
.yecai-deck-ghost:hover{background:#eef5ff;color:#1664ff;border-color:#bcd2ff}
.yecai-deck-limit{transition:background .14s}
.yecai-deck-limit:hover{background:#eef1f6}
.yecai-deck-toggle{transition:background .15s,border-color .15s,color .15s,box-shadow .15s}
.yecai-deck-toggle:hover{box-shadow:0 2px 8px rgba(22,100,255,.18)}
.yecai-deck-card :focus-visible{outline:2px solid #1664ff;outline-offset:2px;border-radius:6px}
@media (prefers-reduced-motion:reduce){.yecai-deck-card,.yecai-deck-examples{animation:none}.yecai-deck-chev,.yecai-deck-row,.yecai-deck-expert{transition:none}}
`

    const deckBaseButton = {
      display: 'inline-flex', alignItems: 'center', gap: '5px', height: '26px', padding: '0 10px',
      fontSize: '12px', lineHeight: 1, borderRadius: '13px', border: `1px solid ${C.primary}`,
      background: C.primaryBg, color: C.primary, cursor: 'pointer', whiteSpace: 'nowrap', userSelect: 'none',
      fontWeight: 600, fontFamily: 'inherit',
    }
    const deckButton = { ...deckBaseButton, borderColor: C.border, background: C.surface, color: C.sub, fontWeight: 500 }
    const deckCardStyle = {
      position: 'fixed', bottom: '76px', left: '50%', transform: 'translateX(-50%)', zIndex: 2147483000,
      width: '400px', maxWidth: 'calc(100vw - 32px)', maxHeight: 'calc(100vh - 200px)', display: 'flex',
      flexDirection: 'column', overflow: 'hidden', padding: 0, borderRadius: '14px', border: `1px solid ${C.border}`,
      background: C.surface,
      boxShadow: '0 24px 64px rgba(11,42,107,.22), 0 6px 18px rgba(31,35,41,.10), 0 0 0 1px rgba(255,255,255,.6) inset',
      fontSize: '12px', lineHeight: 1.6, color: C.text, textAlign: 'left',
    }
    const deckHeaderStyle = {
      position: 'sticky', top: 0, flex: '0 0 auto', zIndex: 1, padding: '14px 16px 12px',
      background: `radial-gradient(120% 140% at 88% -20%, rgba(64,140,255,.55) 0%, rgba(64,140,255,0) 55%), linear-gradient(135deg, ${C.primaryDeep} 0%, ${C.primaryMid} 58%, ${C.primary} 100%)`,
      color: C.surface,
    }
    const deckBodyStyle = {
      flex: '1 1 auto', minHeight: 0, overflowY: 'auto', overscrollBehavior: 'contain',
      padding: '10px 12px 6px', background: `linear-gradient(180deg, ${C.wash} 0%, ${C.surface} 96px)`,
    }
    const deckFooterStyle = {
      position: 'sticky', bottom: 0, flex: '0 0 auto', zIndex: 1, display: 'flex', alignItems: 'center',
      gap: '8px', padding: '9px 12px 11px', background: C.surface, borderTop: `1px solid ${C.line}`,
      boxShadow: '0 -6px 16px rgba(31,35,41,.04)',
    }
    const deckPrimaryStyle = {
      fontSize: '12px', fontWeight: 600, padding: '6px 16px', borderRadius: '8px', border: 'none',
      background: `linear-gradient(135deg, ${C.primary} 0%, #3f83ff 100%)`, color: C.surface,
      cursor: 'pointer', whiteSpace: 'nowrap', boxShadow: '0 3px 10px rgba(22,100,255,.28)',
    }
    const deckGhostStyle = {
      fontSize: '12px', padding: '5px 10px', borderRadius: '8px', border: `1px solid ${C.line}`,
      background: C.surface, color: C.mute, cursor: 'pointer', whiteSpace: 'nowrap', fontFamily: 'inherit',
    }
    const deckLinkStyle = {
      fontSize: '11px', padding: '2px 8px', borderRadius: '999px', border: `1px solid ${C.line}`,
      background: C.surface, color: C.sub, cursor: 'pointer', whiteSpace: 'nowrap', flex: '0 0 auto',
    }
    const deckExpertTitle = {
      display: 'flex', alignItems: 'center', gap: '7px', fontWeight: 600, fontSize: '13px', color: C.text,
      cursor: 'pointer', userSelect: 'none', padding: '4px 6px', lineHeight: 1.6,
    }
    const deckRowStyle = {
      display: 'flex', alignItems: 'center', gap: '8px', padding: '4px 6px', marginTop: '1px',
      borderRadius: '8px', cursor: 'pointer', userSelect: 'none', lineHeight: 1.6,
    }
    const deckIconStyle = {
      display: 'inline-flex', alignItems: 'center', justifyContent: 'center', width: '22px', height: '22px',
      borderRadius: '7px', fontSize: '10px', fontWeight: 700, flex: '0 0 auto', boxShadow: '0 1px 2px rgba(31,35,41,.08)',
    }
    const deckLabelStyle = { color: C.text, fontWeight: 600, flex: '0 0 auto' }
    const deckCapStyle = {
      color: C.mute, fontSize: '11px', flex: '1 1 auto', overflow: 'hidden', textOverflow: 'ellipsis',
      whiteSpace: 'nowrap',
    }
    const deckExampleBox = { display: 'block', margin: '2px 0 6px 16px', paddingLeft: '10px', borderLeft: `2px solid ${C.primaryBg}` }
    const deckExampleRow = { display: 'flex', alignItems: 'center', gap: '8px', padding: '1px 0', lineHeight: 1.5 }
    const deckLimitBox = {
      display: 'block', marginTop: '8px', padding: '6px 10px', borderRadius: '9px', background: C.inset,
      border: `1px solid ${C.line}`,
    }
    const deckCollapse = {
      display: 'flex', alignItems: 'center', gap: '5px', padding: 0, marginBottom: '2px', border: 'none',
      background: 'none', color: C.sub, fontSize: '11px', fontWeight: 600, cursor: 'pointer', fontFamily: 'inherit',
      width: '100%', borderRadius: '6px',
    }
    const deckTagStyle = {
      fontSize: '10px', fontWeight: 600, padding: '1px 7px', borderRadius: '999px',
      background: '#e4f6ee', color: C.success, flex: '0 0 auto', whiteSpace: 'nowrap',
    }

    async function copyExample(text) {
      try { await navigator.clipboard.writeText(text); return true } catch { return false }
    }

    function ExpertDeck(props) {
      const [cardOpen, setCardOpen] = useState(false)
      const [openExpert, setOpenExpert] = useState(undefined)
      const [openDomain, setOpenDomain] = useState(undefined)
      const [limitsOpen, setLimitsOpen] = useState(false)
      const [copied, setCopied] = useState(undefined)
      const mounted = useRef(true)
      const cardRef = useRef(null)
      const btnRef = useRef(null)
      const usePortal = typeof props?.useDocumentPortal === 'function' ? props.useDocumentPortal : () => React.Fragment
      const Portal = usePortal()

      useEffect(() => {
        mounted.current = true
        return () => { mounted.current = false }
      }, [])

      useEffect(() => {
        if (!cardOpen || typeof document === 'undefined') return
        const onKey = (event) => { if (event.key === 'Escape') setCardOpen(false) }
        const onDown = (event) => {
          const target = event.target
          if (cardRef.current && cardRef.current.contains(target)) return
          if (btnRef.current && btnRef.current.contains(target)) return
          setCardOpen(false)
        }
        document.addEventListener('keydown', onKey)
        document.addEventListener('mousedown', onDown)
        return () => {
          document.removeEventListener('keydown', onKey)
          document.removeEventListener('mousedown', onDown)
        }
      }, [cardOpen])

      const openCard = useCallback(() => {
        setOpenExpert(undefined)
        setOpenDomain(undefined)
        setLimitsOpen(false)
        setCardOpen(true)
      }, [])

      const domainCount = CAPABILITY_CATALOG.reduce((total, expert) => total + expert.domains.length, 0)

      const renderDomain = (domain) => {
        const opened = openDomain === domain.id
        const hue = HUES[domain.tone] || HUES.blue
        const toggleOpen = () => setOpenDomain(opened ? undefined : domain.id)
        return h('span', { key: domain.id, style: { display: 'block' } },
          h('span', {
            className: 'yecai-deck-row', 'data-open': opened ? '1' : '0', style: deckRowStyle,
            role: 'button', tabIndex: 0, title: domain.capability, onClick: toggleOpen,
            onKeyDown: (event) => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); toggleOpen() } },
          },
            h('span', { style: { ...deckIconStyle, color: hue.fg, background: `linear-gradient(135deg, ${hue.bg} 0%, ${hue.to} 100%)` } }, domain.icon),
            h('span', { style: deckLabelStyle }, domain.label),
            domain.aux ? h('span', { style: { ...deckTagStyle, fontSize: '9px', padding: '0 5px', background: C.tagBg, color: C.mute, marginRight: '4px' } }, '辅助') : null,
            h('span', { style: deckCapStyle }, domain.capability),
            h('span', { className: 'yecai-deck-chev', 'data-open': opened ? '1' : '0', style: { color: C.mute, fontSize: '9px', flex: '0 0 auto' } }, '▸'),
          ),
          opened ? h('span', { className: 'yecai-deck-examples', style: deckExampleBox },
            domain.examples.map((example) => h('span', { key: example, style: deckExampleRow },
              h('span', { style: { color: C.sub, flex: '1 1 auto', fontSize: '11px' } }, example),
              h('button', {
                type: 'button', className: 'yecai-deck-copy', 'data-done': copied === example ? '1' : '0',
                style: deckLinkStyle, title: '复制这句',
                onClick: () => {
                  void copyExample(example).then((ok) => {
                    if (ok && mounted.current) {
                      setCopied(example)
                      setTimeout(() => { if (mounted.current) setCopied(undefined) }, 1600)
                    }
                  })
                },
              }, copied === example ? '✓ 已复制' : '复制'),
            )),
          ) : null,
        )
      }

      const renderExpert = (expert) => {
        const selected = expert.id === openExpert
        const toggleExpert = () => {
          if (selected) { setOpenExpert(undefined); setOpenDomain(undefined); setLimitsOpen(false) }
          else { setOpenExpert(expert.id); setOpenDomain(undefined); setLimitsOpen(false) }
        }
        return h('span', {
          key: expert.id, className: 'yecai-deck-expert',
          style: { display: 'block', marginTop: '8px', padding: '6px 8px 8px', borderRadius: '11px', border: `1px solid ${C.line}`, background: C.surface },
        },
          h('span', {
            className: 'yecai-deck-expert-head', style: deckExpertTitle,
            role: 'button', tabIndex: 0, 'aria-expanded': selected, onClick: toggleExpert,
            onKeyDown: (event) => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); toggleExpert() } },
          },
            h('span', { className: 'yecai-deck-chev', 'data-open': selected ? '1' : '0', style: { fontSize: '9px', color: C.primary, width: '10px' } }, '▸'),
            expert.label,
            h('span', { style: deckTagStyle }, '可用'),
            h('span', { style: { color: C.mute, fontSize: '11px', fontWeight: 500, marginLeft: 'auto' } }, `${expert.domains.length} 项`),
          ),
          selected ? h('span', { style: { display: 'block' } },
            h('span', { style: { display: 'block', color: C.sub, fontSize: '11px', margin: '2px 6px 6px' } }, expert.summary),
            expert.domains.map(renderDomain),
            expert.limits.length > 0 ? h('span', { style: deckLimitBox },
              h('button', {
                type: 'button', className: 'yecai-deck-limit', style: { ...deckCollapse, padding: '2px 4px' },
                'aria-expanded': limitsOpen, onClick: () => setLimitsOpen(!limitsOpen),
              },
                h('span', { className: 'yecai-deck-chev', 'data-open': limitsOpen ? '1' : '0', style: { fontSize: '9px', color: C.warn } }, '▸'),
                `答不了 ${expert.limits.length} 条`,
              ),
              limitsOpen ? expert.limits.map((limit) => h('span', { key: limit, style: { display: 'block', color: C.sub, fontSize: '11px', lineHeight: 1.6, padding: '0 4px' } }, `· ${limit}`)) : null,
            ) : null,
          ) : null,
        )
      }

      const card = cardOpen ? h('span', {
        ref: cardRef, role: 'dialog', 'aria-label': '易仓业财专家团能力说明',
        className: 'yecai-deck-card', style: deckCardStyle,
      },
        h('span', { style: deckHeaderStyle },
          h('span', { style: { display: 'flex', alignItems: 'center', gap: '8px' } },
            h('span', {
              'aria-hidden': true,
              style: {
                width: '26px', height: '26px', borderRadius: '8px', display: 'inline-flex', alignItems: 'center',
                justifyContent: 'center', background: 'rgba(255,255,255,.16)', border: '1px solid rgba(255,255,255,.28)',
                fontSize: '13px', fontWeight: 800, flex: '0 0 auto',
              },
            }, '财'),
            h('span', { style: { flex: '1 1 auto', minWidth: 0 } },
              h('span', { style: { display: 'block', fontSize: '10px', letterSpacing: '.14em', opacity: 0.72, fontWeight: 600 } }, 'EXPERT TEAM · 插件已启用'),
              h('span', { style: { display: 'block', fontWeight: 700, fontSize: '15px', lineHeight: 1.3 } }, '易仓-业财中心专家团'),
            ),
            h('span', {
              style: {
                flex: '0 0 auto', fontSize: '10px', fontWeight: 600, padding: '3px 9px', borderRadius: '999px',
                background: 'rgba(255,255,255,.14)', border: '1px solid rgba(255,255,255,.26)', whiteSpace: 'nowrap',
              },
            }, `${CAPABILITY_CATALOG.length} 专家 · ${domainCount} 能力`),
          ),
          h('span', { style: { display: 'block', fontSize: '11px', marginTop: '7px', opacity: 0.82 } }, '选择一位专家查看功能，或直接用日常说法提问。'),
        ),
        h('span', { className: 'yecai-deck-scroll', style: deckBodyStyle }, CAPABILITY_CATALOG.map(renderExpert)),
        h('span', { style: deckFooterStyle },
          h('button', { type: 'button', className: 'yecai-deck-ghost', style: deckGhostStyle, title: '收起能力面板', onClick: () => setCardOpen(false) }, '收起面板'),
          h('span', { style: { color: C.mute, fontSize: '11px', flex: '1 1 auto' } }, 'Esc 或点击外部也可收起'),
          h('button', { type: 'button', className: 'yecai-deck-primary', style: deckPrimaryStyle, onClick: () => setCardOpen(false) }, '知道了'),
        ),
      ) : null

      return h(React.Fragment, null,
        h('style', null, YECAI_DECK_CSS),
        h('span', { style: { display: 'inline-flex', alignItems: 'center', position: 'relative' } },
          h('button', {
            ref: btnRef, type: 'button', className: 'yecai-deck-toggle', style: deckBaseButton,
            title: '打开易仓业财专家团能力面板（插件已启用，无需切换模式）',
            'aria-haspopup': 'dialog', 'aria-expanded': cardOpen,
            onClick: () => { if (cardOpen) setCardOpen(false); else openCard() },
          },
            h('span', { 'aria-hidden': true, style: { width: '6px', height: '6px', borderRadius: '50%', background: C.success, flex: '0 0 auto' } }),
            '业财',
          ),
        ),
        card === null ? null : h(Portal, null, card),
      )
    }

    return {
      inject: ['slots'],
      apply(ctx) {
        ctx.slots.inject('plugins.bundle.config', () => ctx.slots.register({
          name: 'plugins.bundle.config',
          key: BUNDLE_KEY,
        }, LoginPanel))
        ctx.slots.inject('conversation.input.left', () => ctx.slots.register({
          name: 'conversation.input.left',
          id: 'yecai-expert-deck',
          order: 10,
        }, ExpertDeck))
      },
      capabilityCatalog: CAPABILITY_CATALOG,
    }
  },
})
