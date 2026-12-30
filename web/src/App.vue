<script setup>
import { ref, onMounted } from 'vue'

const todos = ref([])
const title = ref('')
const pod = ref('')
const error = ref('')

async function load() {
  const res = await fetch('/api/todos')
  if (!res.ok) { error.value = 'API answered ' + res.status; return }
  const data = await res.json()
  todos.value = data.todos
  pod.value = data.pod
  error.value = ''
}

async function add() {
  await fetch('/api/todos', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title: title.value }),
  })
  title.value = ''
  load()
}

onMounted(load)
</script>

<template>
  <h1>Todo</h1>
  <form @submit.prevent="add">
    <input v-model="title" placeholder="new todo">
    <button>Add</button>
  </form>
  <p v-if="error" style="color: red">{{ error }}</p>
  <ul><li v-for="t in todos" :key="t.id">{{ t.title }}</li></ul>
  <small>answered by API Pod: {{ pod }}</small>
</template>
