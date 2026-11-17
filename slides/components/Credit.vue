<script setup lang="ts">
// Attribution line for slides adapted from CC BY 4.0 lessons.
// Usage: <Credit src="coderefinery" />
const props = defineProps<{ src: 'coderefinery' | 'escience' | 'better' }>()

const sources = {
  coderefinery: 'CodeRefinery, “How to document your research software”',
  escience: 'Netherlands eScience Center, “Good practices in research software development” (Carpentries Incubator)',
  better: 'Carpentries Incubator, “Better Research Software”',
}
</script>

<template>
  <div class="absolute left-10 right-10 opacity-50" style="bottom: 46px; font-size: 10px">
    Adapted from {{ sources[props.src] }} · CC BY 4.0
  </div>
</template>
