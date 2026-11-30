// The colour theme: Auto (follow the browser, the default), Lys or Mørk, the
// same choice as on the map. Loaded in <head> without defer, so data-theme is
// on <html> before the first paint and the page never flashes the wrong
// colours. The choice is kept in localStorage in this browser, nowhere else.
;(function () {
  'use strict'

  var KEY = '868web.theme'
  /** Background per theme (--bg in styles.css): the colour of the browser's own UI. */
  var BG = { dark: '#0e1116', light: '#f6f7f9' }
  var query = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null

  function load() {
    try {
      var saved = localStorage.getItem(KEY)
      return saved === 'light' || saved === 'dark' ? saved : 'system'
    } catch {
      return 'system' // storage unavailable: follow the browser
    }
  }

  function save(choice) {
    try {
      if (choice === 'system') localStorage.removeItem(KEY)
      else localStorage.setItem(KEY, choice)
    } catch {
      // Storage blocked or full: the choice just lasts for this visit.
    }
  }

  function apply(choice) {
    var light = choice === 'light' || (choice === 'system' && !!query && query.matches)
    var theme = light ? 'light' : 'dark'
    document.documentElement.setAttribute('data-theme', theme)
    var meta = document.querySelector('meta[name="theme-color"]')
    if (meta) meta.setAttribute('content', BG[theme])
  }

  var choice = load()
  apply(choice)
  if (query) query.addEventListener('change', function () { apply(choice) })

  // The switch is in the page hidden, so it never shows without this script.
  document.addEventListener('DOMContentLoaded', function () {
    var group = document.querySelector('.theme')
    if (!group) return
    group.querySelectorAll('input').forEach(function (input) {
      input.checked = input.value === choice
      input.addEventListener('change', function () {
        choice = input.value
        save(choice)
        apply(choice)
      })
    })
    group.hidden = false
  })
})()
