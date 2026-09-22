filepath = r"f:\project astra\astro_app\src\pages\index.astro"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

css_to_add = """
    /* Modal Animation Transition Styles */
    #case-study-modal {
      transition: opacity 0.3s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.3s;
    }
    #case-study-modal-container {
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.3s ease;
    }
    #case-study-modal.modal-hidden {
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
    }
    #case-study-modal.modal-hidden #case-study-modal-container {
      transform: scale(0.95) translateY(12px);
      opacity: 0;
    }
    #case-study-modal.modal-visible {
      opacity: 1;
      visibility: visible;
      pointer-events: auto;
    }
    #case-study-modal.modal-visible #case-study-modal-container {
      transform: scale(1) translateY(0);
      opacity: 1;
    }

    /* Custom scrollbar for modal */
    .custom-scrollbar::-webkit-scrollbar {
      width: 6px;
    }
    .custom-scrollbar::-webkit-scrollbar-track {
      background: #f1f5f9;
    }
    .custom-scrollbar::-webkit-scrollbar-thumb {
      background: #cbd5e1;
      border-radius: 9999px;
    }
    .custom-scrollbar::-webkit-scrollbar-thumb:hover {
      background: #94a3b8;
    }
"""

if '#case-study-modal.modal-hidden' not in content:
    # Insert before the closing </style>
    content = content.replace('</style>', f'{css_to_add}\n  </style>')
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Injected CSS into index.astro!")
else:
    print("CSS already exists.")
