import re
import json

filepath = r"f:\project astra\astro_app\src\pages\service.astro"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add onclick handlers to service cards
def add_onclick(match):
    full_card_content = match.group(0)
    # Extract the heading text
    heading_match = re.search(r'<h4[^>]*>(.*?)<\/h4>', full_card_content)
    if not heading_match:
        return full_card_content # Unchanged if no heading found
    
    heading = heading_match.group(1).strip()
    
    # Generate an ID key based on the heading
    if 'SEO' in heading:
        key = 'seo'
    elif 'Google Ads' in heading:
        key = 'google-ads'
    elif 'Meta Ads' in heading:
        key = 'meta-ads'
    elif 'TikTok Ads' in heading:
        key = 'tiktok-ads'
    elif 'Google Profile' in heading:
        key = 'google-profile'
    elif 'Web Development' in heading:
        key = 'web-development'
    elif 'App Development' in heading:
        key = 'app-development'
    elif 'Agent Integration' in heading:
        key = 'ai-agent-integration'
    elif 'Automation' in heading:
        key = 'ai-automation'
    elif 'AI Integration' in heading:
        key = 'ai-integration'
    else:
        key = heading.lower().replace(' ', '-')
        
    # Replace the opening div to include onclick
    div_start = match.group(1)
    new_div_start = div_start.replace('cursor-pointer"', f'cursor-pointer" onclick="openServiceModal(\'{key}\')"')
    return full_card_content.replace(div_start, new_div_start)

pattern = r'(<div class="group service-card-interactive[^>]*>)([\s\S]*?<\/h4>)'
content = re.sub(pattern, add_onclick, content)

# 2. Define the HTML and JS for the Modal
modal_code = """
<!-- BEGIN: Service Details Modal -->
<div aria-labelledby="service-modal-title" aria-modal="true" class="hidden fixed inset-0 z-[100] flex items-center justify-center p-4 sm:p-6 bg-black/60 backdrop-blur-md overflow-y-auto opacity-0 transition-opacity duration-300" id="service-details-modal" role="dialog">
  <!-- Modal Dialog Container -->
  <div class="relative w-full max-w-2xl bg-white rounded-3xl shadow-2xl border border-slate-200/80 overflow-hidden my-auto transform scale-95 transition-transform duration-300 flex flex-col" id="service-modal-container">
    
    <!-- Top Bar with Close Button -->
    <div class="relative bg-slate-50 px-6 py-4 border-b border-slate-100 flex items-center justify-between shrink-0">
      <span class="bg-orange-100 text-brand-orange text-[10px] font-bold px-2.5 py-1 rounded-full uppercase tracking-wider shadow-sm" id="service-modal-category">
        Category
      </span>
      <button aria-label="Close modal" class="w-8 h-8 rounded-full bg-slate-200 hover:bg-brand-orange text-slate-500 hover:text-white flex items-center justify-center transition-all duration-200 focus:outline-none shadow-sm group" onclick="closeServiceModal()" type="button">
        <svg class="w-4 h-4 transition-transform duration-200 group-hover:rotate-90" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path>
        </svg>
      </button>
    </div>

    <!-- Scrollable Body Content -->
    <div class="overflow-y-auto p-6 sm:p-8 space-y-6">
      
      <!-- Icon and Title -->
      <div class="flex items-start gap-4">
        <div class="w-14 h-14 rounded-2xl bg-orange-50 text-brand-orange flex items-center justify-center shrink-0 shadow-inner border border-orange-100/50" id="service-modal-icon-container">
          <!-- SVG injected here -->
        </div>
        <div>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight leading-tight" id="service-modal-title">
            Service Title
          </h2>
          <p class="text-sm text-slate-500 mt-1 font-medium" id="service-modal-tagline">
            Tagline goes here.
          </p>
        </div>
      </div>

      <!-- Description -->
      <div class="bg-slate-50 p-5 rounded-2xl border border-slate-100">
        <p class="text-sm text-slate-600 leading-relaxed" id="service-modal-description">
          Detailed description of the service.
        </p>
      </div>

      <!-- Key Benefits / Features -->
      <div>
        <h4 class="text-xs font-bold text-slate-900 uppercase tracking-wider mb-3">Key Features & Benefits</h4>
        <ul class="grid grid-cols-1 sm:grid-cols-2 gap-3" id="service-modal-features">
          <!-- List items injected here -->
        </ul>
      </div>

    </div>

    <!-- Modal Footer CTA -->
    <div class="bg-slate-50 px-6 sm:px-8 py-5 border-t border-slate-100 flex items-center justify-between gap-4 shrink-0">
      <span class="text-xs text-slate-500 font-medium hidden sm:inline-block">Ready to get started?</span>
      <div class="flex items-center space-x-3 w-full sm:w-auto justify-end">
        <button class="px-5 py-2.5 rounded-full text-xs font-semibold text-slate-600 hover:text-slate-900 hover:bg-slate-200 transition-colors duration-200" onclick="closeServiceModal()" type="button">
          Cancel
        </button>
        <a class="inline-flex items-center justify-center px-6 py-2.5 rounded-full text-xs font-semibold text-white bg-brand-orange hover:bg-[#e04a04] hover:shadow-lg hover:shadow-orange-500/25 transition-all duration-200 shadow-md" href="#contact">
          Start Project <span class="ml-1.5">→</span>
        </a>
      </div>
    </div>

  </div>
</div>
<!-- END: Service Details Modal -->

<!-- BEGIN: Service Modal Logic -->
<script is:inline>
  const serviceData = {
    'web-development': {
      category: 'Build',
      title: 'Web Development',
      tagline: 'Custom, fast and responsive websites built for your brand.',
      description: 'We engineer highly optimized, fully responsive web applications that deliver exceptional user experiences. From corporate landing pages to complex e-commerce platforms, our code is clean, secure, and built to scale with your growing business needs.',
      features: ['Lightning Fast Load Times', 'Responsive Mobile-First Design', 'SEO-Optimized Architecture', 'Custom CMS Integration'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>'
    },
    'app-development': {
      category: 'Build',
      title: 'App Development',
      tagline: 'Modern mobile applications for iOS and Android.',
      description: 'Transform your ideas into powerful mobile applications. We specialize in native and cross-platform app development (Flutter/React Native), ensuring a smooth, native-like experience across all devices with robust back-end integrations.',
      features: ['Cross-Platform Compatibility', 'Intuitive UI/UX Design', 'Secure API Integrations', 'Ongoing Maintenance & Support'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.5 1.5H8.25A2.25 2.25 0 006 3.75v16.5a2.25 2.25 0 002.25 2.25h7.5A2.25 2.25 0 0018 20.25V3.75a2.25 2.25 0 00-2.25-2.25H13.5m-3 0V3h3V1.5m-3 0h3m-3 18.75h3"></path></svg>'
    },
    'ai-automation': {
      category: 'Intelligence',
      title: 'AI Automation',
      tagline: 'Automate repetitive tasks and streamline workflows.',
      description: 'Free up your team\\'s valuable time by automating manual, repetitive tasks using cutting-edge AI technologies. We design custom automated workflows that reduce human error, drastically cut operational costs, and increase overall efficiency.',
      features: ['Custom Workflow Automation', 'Data Entry Automation', 'Cost & Time Reduction', 'Scalable System Architecture'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 13.5l10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75z"></path></svg>'
    },
    'ai-agent-integration': {
      category: 'Intelligence',
      title: 'AI Agent Integration',
      tagline: 'Connect AI agents to your website and applications.',
      description: 'Deploy intelligent conversational AI agents on your platform. These smart assistants can handle customer support 24/7, qualify leads dynamically, and guide users through your sales funnel without requiring human intervention.',
      features: ['24/7 Customer Support', 'Automated Lead Qualification', 'Natural Language Processing', 'Seamless Platform Integration'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M14.25 9.75L16.5 12l-2.25 2.25m-4.5 0L7.5 12l2.25-2.25M6 20.25h12A2.25 2.25 0 0020.25 18V6A2.25 2.25 0 0018 3.75H6A2.25 2.25 0 003.75 6v12A2.25 2.25 0 006 20.25z"></path></svg>'
    },
    'ai-integration': {
      category: 'Intelligence',
      title: 'AI Integration',
      tagline: 'Integrate AI into your existing systems and tools.',
      description: 'Enhance your existing software stack with powerful AI capabilities. Whether it is adding predictive analytics to your CRM or integrating OpenAI APIs into your proprietary dashboard, we seamlessly connect modern AI to your legacy systems.',
      features: ['Custom API Integrations', 'Predictive Analytics', 'CRM & ERP Enhancements', 'Data Security Compliance'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13.19 8.688a4.5 4.5 0 011.242 7.244l-4.5 4.5a4.5 4.5 0 01-6.364-6.364l1.757-1.757m13.35-.622l1.757-1.757a4.5 4.5 0 00-6.364-6.364l-4.5 4.5a4.5 4.5 0 001.242 7.244"></path></svg>'
    },
    'seo': {
      category: 'Grow',
      title: 'SEO • GEO • AEO',
      tagline: 'Rank higher on search engines and AI-driven platforms.',
      description: 'Achieve total search dominance. We optimize your brand not just for traditional search engines (SEO), but also for hyper-local geographic searches (GEO) and modern AI-driven conversational search engines (AEO) to ensure maximum visibility.',
      features: ['On-Page & Technical SEO', 'Local SEO (GEO) Optimization', 'AI Engine Optimization (AEO)', 'Comprehensive Keyword Strategy'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607zM10.5 7.5v6m3-3h-6"></path></svg>'
    },
    'google-ads': {
      category: 'Grow',
      title: 'Google Ads',
      tagline: 'Target the right audience with high-converting campaigns.',
      description: 'Drive immediate, high-intent traffic to your website. Our certified Google Ads specialists design, manage, and continuously optimize search, display, and Performance Max campaigns to maximize your Return on Ad Spend (ROAS).',
      features: ['High-Intent Search Campaigns', 'Display & Retargeting', 'Performance Max Setup', 'A/B Testing & Optimization'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v12m-3-2.818l.879.659c1.171.879 3.07.879 4.242 0 1.172-.879 1.172-2.303 0-3.182C13.536 12.219 12.768 12 12 12c-.725 0-1.45-.22-2.003-.659-1.106-.879-1.106-2.303 0-3.182s2.9-.879 4.006 0l.415.33M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>'
    },
    'meta-ads': {
      category: 'Grow',
      title: 'Meta Ads',
      tagline: 'Grow your brand with Facebook & Instagram ads.',
      description: 'Leverage the immense user bases of Facebook and Instagram. We create visually compelling ad creatives and deploy hyper-targeted audience strategies to generate qualified leads and skyrocket your direct consumer sales.',
      features: ['Advanced Audience Targeting', 'High-Converting Ad Creatives', 'Lead Generation Campaigns', 'Pixel Tracking & Analytics'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995 5.995 0 00-5.058 2.772m0 0a3 3 0 00-4.681 2.72 8.986 8.986 0 003.74.477m.94-3.197a5.971 5.971 0 00-.94 3.197M15 6.75a3 3 0 11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z"></path></svg>'
    },
    'tiktok-ads': {
      category: 'Grow',
      title: 'TikTok Ads',
      tagline: 'Reach new audiences and boost your direct sales.',
      description: 'Tap into the fastest-growing social network. We script, produce, and manage viral-style TikTok ad campaigns that resonate with modern consumers, driving massive engagement and immediate conversions at a highly efficient CPA.',
      features: ['Viral Creative Strategy', 'UGC Content Creation', 'Spark Ads Setup', 'High Engagement Tracking'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5.25 5.653c0-.856.917-1.398 1.667-.986l11.54 6.348a1.125 1.125 0 010 1.971l-11.54 6.347a1.125 1.125 0 01-1.667-.985V5.653z"></path></svg>'
    },
    'google-profile': {
      category: 'Grow',
      title: 'Google Profile',
      tagline: 'Improve local presence and acquire nearby customers.',
      description: 'Dominate local search results. We fully optimize your Google Business Profile, manage customer reviews, and ensure your business appears precisely when nearby customers are actively searching for your services.',
      features: ['Profile Optimization', 'Local Map Ranking', 'Review Management System', 'Monthly Insight Reporting'],
      icon: '<svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 10.5a3 3 0 11-6 0 3 3 0 016 0z" /><path stroke-linecap="round" stroke-linejoin="round" d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1115 0z"></path></svg>'
    }
  };

  function openServiceModal(key) {
    const data = serviceData[key];
    if (!data) return;

    // Populate data
    document.getElementById('service-modal-category').textContent = data.category;
    document.getElementById('service-modal-title').textContent = data.title;
    document.getElementById('service-modal-tagline').textContent = data.tagline;
    document.getElementById('service-modal-description').textContent = data.description;
    document.getElementById('service-modal-icon-container').innerHTML = data.icon;
    
    // Populate features list
    const featuresList = document.getElementById('service-modal-features');
    featuresList.innerHTML = '';
    data.features.forEach(feature => {
      const li = document.createElement('li');
      li.className = 'flex items-center gap-2 text-sm text-slate-700 bg-white p-2 rounded-lg border border-slate-100 shadow-sm';
      li.innerHTML = `<svg class="w-4 h-4 text-brand-orange shrink-0" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"></path></svg> <span>${feature}</span>`;
      featuresList.appendChild(li);
    });

    // Show modal
    const modal = document.getElementById('service-details-modal');
    const container = document.getElementById('service-modal-container');
    
    modal.classList.remove('hidden');
    // Trigger reflow
    void modal.offsetWidth;
    
    modal.classList.remove('opacity-0');
    modal.classList.add('opacity-100');
    
    container.classList.remove('scale-95');
    container.classList.add('scale-100');
    
    document.body.style.overflow = 'hidden'; // Prevent scrolling
  }

  function closeServiceModal() {
    const modal = document.getElementById('service-details-modal');
    const container = document.getElementById('service-modal-container');
    
    modal.classList.remove('opacity-100');
    modal.classList.add('opacity-0');
    
    container.classList.remove('scale-100');
    container.classList.add('scale-95');
    
    setTimeout(() => {
      modal.classList.add('hidden');
      document.body.style.overflow = '';
    }, 300);
  }

  // Close modal when clicking outside
  document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('service-details-modal');
    const container = document.getElementById('service-modal-container');
    if (modal && container) {
      modal.addEventListener('click', (e) => {
        if (!container.contains(e.target)) {
          closeServiceModal();
        }
      });
    }
  });
</script>
<!-- END: Service Modal Logic -->
"""

# Inject before </body>
content = content.replace('</body>', f'{modal_code}\n</body>')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Injected successfully!")
