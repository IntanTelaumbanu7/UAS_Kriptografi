const examples = {
    des: {
        hex: {
            encrypt: {
                data: '0123456789ABCDEF',
                key: '133457799BBCDFF1',
                mode: 'encrypt',
                format: 'hex'
            },
            decrypt: {
                data: '85E813540F0AB405',
                key: '133457799BBCDFF1',
                mode: 'decrypt',
                format: 'hex'
            }
        },
        bin: {
            encrypt: {
                data: '0000000100100011010001010110011110001001101010111100110111101111',
                key: '0001001100110100010101110111100110011011101111001101111111110001',
                mode: 'encrypt',
                format: 'bin'
            },
            decrypt: {
                data: '1000010111101000000100110101010000001111000010101011010000000101',
                key: '0001001100110100010101110111100110011011101111001101111111110001',
                mode: 'decrypt',
                format: 'bin'
            }
        }
    },
    sdes: {
        encrypt: {
            data: '10101010',
            key: '1010000010',
            mode: 'encrypt'
        },
        decrypt: {
            data: '10110010',
            key: '1010000010',
            mode: 'decrypt'
        }
    },
    aes: {
        encrypt: {
            data: '00112233445566778899AABBCCDDEEFF',
            key: '000102030405060708090A0B0C0D0E0F',
            mode: 'encrypt'
        },
        decrypt: {
            data: '69C4E0D86A7B0430D8CDB78070B4C55A',
            key: '000102030405060708090A0B0C0D0E0F',
            mode: 'decrypt'
        }
    },
    saes: {
        hex: {
            encrypt: {
                data: 'A0B3',
                key: '4AF5',
                mode: 'encrypt',
                format: 'hex'
            },
            decrypt: {
                data: 'CABA',
                key: '4AF5',
                mode: 'decrypt',
                format: 'hex'
            }
        },
        bin: {
            encrypt: {
                data: '1010000010110011',
                key: '0100101011110101',
                mode: 'encrypt',
                format: 'bin'
            },
            decrypt: {
                data: '1100101010111010',
                key: '0100101011110101',
                mode: 'decrypt',
                format: 'bin'
            }
        }
    }
};

function setTheme(theme) {
    if (theme === 'dark') {
        document.body.classList.add('dark-mode');
        document.querySelector('.theme-label').textContent = 'Light Mode';
        document.querySelector('#theme-toggle i').classList.replace('fa-moon', 'fa-sun');
        localStorage.setItem('theme', 'dark');
    } else {
        document.body.classList.remove('dark-mode');
        document.querySelector('.theme-label').textContent = 'Dark Mode';
        document.querySelector('#theme-toggle i').classList.replace('fa-sun', 'fa-moon');
        localStorage.setItem('theme', 'light');
    }
}

function getPreferredTheme() {
    const stored = localStorage.getItem('theme');
    if (stored) return stored;
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

function showCopyNotification(message) {
    const toast = document.querySelector('#copy-notification');
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('visible');
    setTimeout(() => toast.classList.remove('visible'), 1600);
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showCopyNotification('Berhasil disalin.');
    });
}

function initTheme() {
    setTheme(getPreferredTheme());
    document.querySelector('#theme-toggle').addEventListener('click', () => {
        setTheme(document.body.classList.contains('dark-mode') ? 'light' : 'dark');
    });
}

function initSmoothScroll() {
    document.querySelectorAll('a.nav-link[href^="#"]').forEach(link => {
        link.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
}

function initToggleDetails() {
    document.querySelectorAll('.toggle-details').forEach(button => {
        button.addEventListener('click', () => {
            const target = document.querySelector(button.dataset.target);
            if (!target) return;
            target.classList.toggle('d-none');
            button.textContent = target.classList.contains('d-none') ? 'Tampilkan Solusi Penyelesaian' : 'Sembunyikan Solusi Penyelesaian';
            if (!target.classList.contains('d-none')) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
}

function initExamples() {
    document.querySelectorAll('.use-example').forEach(button => {
        button.addEventListener('click', () => {
            const module = button.dataset.module;
            const form = button.closest('form');
            if (!form) return;
            const modeSelect = form.querySelector('[name="mode"]');
            const formatSelect = form.querySelector('[name="format"]');
            const mode = modeSelect ? modeSelect.value : 'encrypt';
            const format = button.dataset.format || (formatSelect ? formatSelect.value : 'hex');
            let example;

            if (examples[module] && examples[module][format] && examples[module][format][mode]) {
                example = examples[module][format][mode];
            } else if (examples[module] && examples[module][mode]) {
                example = examples[module][mode];
            }

            if (!example) return;
            Object.keys(example).forEach(key => {
                const input = form.querySelector(`[name="${key}"]`);
                if (input) input.value = example[key];
            });
            if (formatSelect) {
                formatSelect.value = example.format || format;
            }
            if (modeSelect) {
                modeSelect.value = example.mode;
            }
        });
    });
}

function initResetButtons() {
    document.querySelectorAll('.module-form').forEach(form => {
        form.addEventListener('reset', event => {
            event.preventDefault();
            form.querySelectorAll('input[type="text"], textarea').forEach(field => field.value = '');
            form.querySelectorAll('select').forEach(select => select.selectedIndex = 0);
            const card = form.closest('.module-card');
            if (card) {
                const resultSection = card.querySelector('.module-result');
                const details = card.querySelector('.module-details');
                if (resultSection) resultSection.innerHTML = '';
                if (details) details.classList.add('d-none');
                const toggle = card.querySelector('.toggle-details');
                if (toggle) toggle.textContent = 'Tampilkan Solusi Penyelesaian';
                card.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
}

function initUseResultForDecrypt() {
    document.querySelectorAll('.use-result-for-decrypt').forEach(button => {
        button.addEventListener('click', () => {
            const module = button.dataset.module;
            const output = button.dataset.output;
            const key = button.dataset.key;
            const format = button.dataset.format || 'hex';

            const moduleCard = button.closest('.module-card');
            if (!moduleCard) return;
            const form = moduleCard.querySelector('form');
            if (!form) return;

            const modeSelect = form.querySelector('[name="mode"]');
            const dataInput = form.querySelector('[name="data"]');
            const keyInput = form.querySelector('[name="key"]');
            const formatSelect = form.querySelector('[name="format"]');

            if (modeSelect) modeSelect.value = 'decrypt';
            if (dataInput) dataInput.value = output;
            if (keyInput) keyInput.value = key;
            if (formatSelect) formatSelect.value = format;

            if (module === 'des' && formatSelect) {
                formatSelect.value = format;
            }
        });
    });
}

function initCopyButtons() {
    document.querySelectorAll('[data-copy-target]').forEach(button => {
        button.addEventListener('click', () => {
            const targetSelector = button.dataset.copyTarget;
            const target = document.querySelector(targetSelector);
            if (!target) return;
            copyToClipboard(target.textContent.trim());
        });
    });
}

function createNotificationElement() {
    if (!document.querySelector('#copy-notification')) {
        const toast = document.createElement('div');
        toast.id = 'copy-notification';
        document.body.appendChild(toast);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    createNotificationElement();
    initTheme();
    initSmoothScroll();
    initToggleDetails();
    initExamples();
    initResetButtons();
    initCopyButtons();
    initUseResultForDecrypt();
});
