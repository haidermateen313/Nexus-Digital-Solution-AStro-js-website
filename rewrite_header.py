import os

header_path = r"f:\project astra\astro_app\src\components\Header.astro"

with open(header_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the split point
split_marker = '<style data-purpose="typography">'
split_index = content.find(split_marker)

if split_index == -1:
    print("Error: Could not find split marker.")
    exit(1)

bottom_styles = content[split_index:]

new_header = """---
const pathname = Astro.url.pathname;
const currentPath = pathname.endsWith('/') && pathname.length > 1 ? pathname.slice(0, -1) : pathname;

const checkActive = (path) => {
    if (path === '/') return currentPath === '/';
    return currentPath.startsWith(path);
};

// Desktop links hover effect
const activeClass = "text-brand-orange font-bold relative after:content-[''] after:absolute after:-bottom-1.5 after:left-1/2 after:-translate-x-1/2 after:w-1/2 after:h-0.5 after:bg-brand-orange after:rounded-full transition-colors";
const inactiveClass = "text-slate-600 font-medium hover:text-brand-orange transition-colors relative after:content-[''] after:absolute after:-bottom-1.5 after:left-1/2 after:-translate-x-1/2 after:w-0 after:h-0.5 after:bg-brand-orange after:rounded-full hover:after:w-1/2 after:transition-all after:duration-300";

// Mobile links hover effect
const mobileActiveClass = "block py-3.5 px-6 text-brand-orange font-bold bg-orange-50/70 rounded-xl transition-colors border-l-4 border-brand-orange shadow-sm";
const mobileInactiveClass = "block py-3.5 px-6 text-slate-600 font-semibold hover:bg-slate-50 hover:text-brand-orange rounded-xl transition-all border-l-4 border-transparent hover:border-orange-200";
---

<header class="sticky top-0 z-40 bg-white/90 backdrop-blur-md border-b border-slate-100 transition-all shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-20">
      
      <!-- Brand Logo -->
      <a aria-label="Nexus Digital Solutions Home" class="flex items-center gap-3 group" href="/">
        <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-indigo-500 via-purple-500 to-orange-500 p-0.5 flex items-center justify-center shadow-sm group-hover:scale-105 group-hover:rotate-3 transition-transform duration-300">
          <div class="w-full h-full bg-white rounded-[10px] flex items-center justify-center p-1.5">
            <svg class="w-full h-full text-indigo-600" fill="none" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path d="M4 19L12 4L20 19L16 19L12 11L8 19H4Z" fill="url(#nexus-grad)"></path>
              <defs>
                <linearGradient gradientUnits="userSpaceOnUse" id="nexus-grad" x1="4" x2="20" y1="4" y2="19">
                  <stop stop-color="#4F46E5"></stop>
                  <stop offset="0.5" stop-color="#8B5CF6"></stop>
                  <stop offset="1" stop-color="#FF5A1F"></stop>
                </linearGradient>
              </defs>
            </svg>
          </div>
        </div>
        <div class="flex flex-col">
          <span class="font-extrabold text-lg tracking-tight text-slate-900 leading-none group-hover:text-brand-orange transition-colors">NEXUS</span>
          <span class="text-[9px] font-semibold tracking-widest text-slate-500 uppercase mt-0.5">Digital Solutions</span>
        </div>
      </a>

      <!-- Desktop Navigation Links -->
      <nav class="hidden md:flex items-center space-x-8 text-sm">
        <a class={checkActive("/") ? activeClass : inactiveClass} href="/">Home</a>
        <a class={checkActive("/service") ? activeClass : inactiveClass} href="/service">Services</a>
        <a class={checkActive("/solutions") ? activeClass : inactiveClass} href="/solutions">Solutions</a>
        <a class={checkActive("/work") ? activeClass : inactiveClass} href="/work">Work</a>
        <a class={checkActive("/about") ? activeClass : inactiveClass} href="/about">About</a>
        <a class={checkActive("/contacts") ? activeClass : inactiveClass} href="/contacts">Contact</a>
      </nav>

      <!-- Header CTA Button (Desktop) -->
      <div class="hidden md:flex items-center">
        <a class="group inline-flex items-center justify-center px-6 py-2.5 rounded-full text-sm font-semibold text-white bg-gradient-to-r from-brand-orange to-orange-500 hover:from-orange-500 hover:to-orange-600 shadow-md hover:shadow-orange-500/25 transition-all hover:scale-105 active:scale-95" href="/contacts">
          <span>Start Your Project</span>
          <svg class="w-4 h-4 ml-2 transition-transform duration-200 group-hover:translate-x-1" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path d="M13.5 4.5L21 12m0 0l-7.5 7.5M21 12H3" stroke-linecap="round" stroke-linejoin="round"></path></svg>
        </a>
      </div>

      <!-- Mobile Hamburger Button -->
      <div class="flex items-center md:hidden ml-auto">
        <button id="mobile-menu-btn" aria-label="Toggle Menu" class="p-2 text-slate-600 hover:text-brand-orange bg-slate-50 rounded-lg transition-colors active:scale-95 border border-slate-100">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" id="hamburger-icon">
            <path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"></path>
          </svg>
        </button>
      </div>

    </div>
  </div>
</header>

<!-- Mobile Navigation Overlay & Drawer -->
<div id="mobile-menu-overlay" class="fixed inset-0 z-[50] bg-slate-900/40 backdrop-blur-sm transition-opacity duration-300 opacity-0 pointer-events-none md:hidden"></div>

<div id="mobile-menu-drawer" class="fixed top-0 right-0 z-[60] w-[85%] max-w-sm h-screen bg-white shadow-2xl transition-transform duration-300 translate-x-full md:hidden flex flex-col">
  <!-- Drawer Header -->
  <div class="flex items-center justify-between px-6 h-20 border-b border-slate-100 bg-white">
    <div class="flex items-center gap-3">
        <div class="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 via-purple-500 to-orange-500 p-0.5 flex items-center justify-center shadow-sm">
          <div class="w-full h-full bg-white rounded-[7px] flex items-center justify-center p-1">
            <svg class="w-full h-full text-indigo-600" fill="none" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path d="M4 19L12 4L20 19L16 19L12 11L8 19H4Z" fill="url(#nexus-grad-mobile)"></path>
              <defs>
                <linearGradient gradientUnits="userSpaceOnUse" id="nexus-grad-mobile" x1="4" x2="20" y1="4" y2="19">
                  <stop stop-color="#4F46E5"></stop>
                  <stop offset="0.5" stop-color="#8B5CF6"></stop>
                  <stop offset="1" stop-color="#FF5A1F"></stop>
                </linearGradient>
              </defs>
            </svg>
          </div>
        </div>
        <span class="font-extrabold text-lg tracking-tight text-slate-900">NEXUS</span>
    </div>
    <button id="mobile-menu-close" aria-label="Close Menu" class="p-2 text-slate-400 hover:text-brand-orange bg-slate-50 rounded-lg transition-colors active:scale-95 border border-slate-100">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"></path>
      </svg>
    </button>
  </div>

  <!-- Drawer Links -->
  <nav class="flex flex-col flex-grow px-4 py-6 space-y-2 overflow-y-auto">
    <a class={checkActive("/") ? mobileActiveClass : mobileInactiveClass} href="/">Home</a>
    <a class={checkActive("/service") ? mobileActiveClass : mobileInactiveClass} href="/service">Services</a>
    <a class={checkActive("/solutions") ? mobileActiveClass : mobileInactiveClass} href="/solutions">Solutions</a>
    <a class={checkActive("/work") ? mobileActiveClass : mobileInactiveClass} href="/work">Work</a>
    <a class={checkActive("/about") ? mobileActiveClass : mobileInactiveClass} href="/about">About</a>
    <a class={checkActive("/contacts") ? mobileActiveClass : mobileInactiveClass} href="/contacts">Contact</a>
  </nav>

  <!-- Drawer Footer -->
  <div class="p-6 border-t border-slate-100 bg-slate-50 pb-safe">
    <a class="flex items-center justify-center w-full px-6 py-4 rounded-xl text-sm font-bold text-white bg-gradient-to-r from-brand-orange to-orange-500 hover:from-orange-500 hover:to-orange-600 shadow-md shadow-orange-500/20 active:scale-95 transition-all" href="/contacts">
      Start Your Project
    </a>
  </div>
</div>

<script is:inline>
  document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('mobile-menu-btn');
    const closeBtn = document.getElementById('mobile-menu-close');
    const overlay = document.getElementById('mobile-menu-overlay');
    const drawer = document.getElementById('mobile-menu-drawer');
    
    if (btn && drawer && overlay) {
      const closeMenu = () => {
        overlay.classList.remove('opacity-100', 'pointer-events-auto');
        overlay.classList.add('opacity-0', 'pointer-events-none');
        
        drawer.classList.remove('translate-x-0');
        drawer.classList.add('translate-x-full');
        
        document.body.style.overflow = '';
      };

      const openMenu = () => {
        overlay.classList.remove('opacity-0', 'pointer-events-none');
        overlay.classList.add('opacity-100', 'pointer-events-auto');
        
        drawer.classList.remove('translate-x-full');
        drawer.classList.add('translate-x-0');
        
        document.body.style.overflow = 'hidden';
      };

      btn.addEventListener('click', openMenu);
      if (closeBtn) closeBtn.addEventListener('click', closeMenu);
      if (overlay) overlay.addEventListener('click', closeMenu);

      // Close menu on link click inside drawer
      drawer.querySelectorAll('a').forEach(link => {
        link.addEventListener('click', closeMenu);
      });
    }
  });
</script>
"""

with open(header_path, 'w', encoding='utf-8') as f:
    f.write(new_header + bottom_styles)

print("Header successfully rewritten.")
