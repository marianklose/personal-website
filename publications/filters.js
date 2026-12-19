// Without JavaScript the controls stay hidden and all entries remain readable.
(() => {
    const filters = document.querySelector(".pub-filters");
    const toggle = filters.querySelector(".pub-toggle");
    const reset = filters.querySelector(".pub-reset");
    const status = filters.querySelector('[role="status"]');
    const options = filters.querySelector("fieldset");
    const choices = [...options.querySelectorAll("input")];
    const years = [...document.querySelectorAll("main section.pub-year")].map(section => ({
        section,
        rows: [...section.querySelectorAll(":scope > p")],
        links: document.querySelectorAll(`#TOC a[href="#${section.id}"], .pub-years a[href="#${section.id}"]`),
    }));
    const total = years.reduce((sum, year) => sum + year.rows.length, 0);

    function update() {
        const selected = choices.filter(input => input.checked).map(input => input.value);
        let visible = 0;
        for (const {section, rows, links} of years) {
            const before = visible;
            for (const row of rows) {
                row.hidden = selected.length > 0 && !selected.some(kind => row.querySelector(".pub-" + kind));
                if (!row.hidden) visible++;
            }
            section.hidden = visible === before;
            for (const link of links) {
                (link.closest("li") || link).hidden = section.hidden;
            }
        }
        status.textContent = visible === total ? `${total} entries` : `${visible} of ${total} entries`;
        reset.hidden = !selected.length;
    }

    function setOpen(open) {
        toggle.setAttribute("aria-expanded", String(open));
        options.hidden = !open;
    }

    toggle.addEventListener("click", () => setOpen(options.hidden));
    filters.addEventListener("keydown", event => {
        if (event.key === "Escape" && !options.hidden) {
            setOpen(false);
            toggle.focus();
        }
    });
    options.addEventListener("change", update);
    reset.addEventListener("click", () => {
        choices.forEach(input => { input.checked = false; });
        update();
        toggle.focus();
    });

    update();
    filters.hidden = false;
})();
