# Memory and performance

## 91. Resource budgets
Set per-workload latency, throughput, RAM, CPU, I/O, network and cost budgets using representative baselines. Record normal, peak and sustained demand, dataset and device class.

## 92. Application memory
Profile heap, resident memory and retained objects during repeated journeys. Stream large inputs, bound queues, clean up resources and limit parallel work. Confirm memory stabilises after load subsides.

## 93. Browser efficiency
Split routes, optimise media, virtualise large lists and cancel stale requests. Remove listeners on teardown. Compare heap and interaction latency after repeated navigation, filtering and file previews.

## 94. Database memory
Estimate shared buffers plus concurrent query, sort and connection demand. Observe spills, cache pressure and pool waits. Test changes under mixed reads and writes while retaining host headroom.

## 95. Cache controls
Define keys including tenant and access scope, size limits, expiry, eviction, invalidation and refresh coordination. Verify permission changes, stale reads, cold starts and outage fallback against the authoritative source.

## 96. Infrastructure capacity
Size requests and quotas from measurements. Include temporary storage, backup windows and co-located jobs. Observe memory pressure, swapping, throttling and out-of-memory events. Gate new work before displacing critical jobs.

## 97. Performance regression
Run comparable load, burst and soak tests in approved environments. Compare percentiles, errors, peak memory and recovery against the baseline. Preserve profiles and investigate material regressions before accepting the change.
