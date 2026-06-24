/*
=========================================
SuperNova Main Animation
=========================================
*/

document.addEventListener("DOMContentLoaded", () => {

    const hero = document.querySelector(".hero-content");
    const plane = document.querySelector(".airplane-path");
    const sun = document.querySelector(".sun-glow");
    const purple = document.querySelector(".purple-glow");
    const badge = document.querySelector(".badge");

    /* -------------------------------
       Initial Fade
    ------------------------------- */

    hero.animate(
        [
            {
                opacity: 0,
                transform: "translateY(40px)"
            },
            {
                opacity: 1,
                transform: "translateY(0)"
            }
        ],
        {
            duration: 900,
            easing: "ease-out",
            fill: "forwards"
        }
    );



    /* -------------------------------
       Floating Badge
    ------------------------------- */

    let time = 0;

    function animateBadge() {

        time += 0.02;

        badge.style.transform =
            `translateY(${Math.sin(time) * 4}px)`;

        requestAnimationFrame(animateBadge);

    }

    animateBadge();



    /* -------------------------------
       Mouse Parallax
    ------------------------------- */

    document.addEventListener("mousemove", (e) => {

        const x = (e.clientX / window.innerWidth - 0.5);
        const y = (e.clientY / window.innerHeight - 0.5);



        plane.style.transform =

            `translate(${x * 20}px, ${y * 20}px)`;



        sun.style.transform =

            `translate(${x * 30}px, ${y * 25}px)`;



        purple.style.transform =

            `translate(${-x * 25}px, ${-y * 25}px)`;

    });



    /* -------------------------------
       Search Button Hover Glow
    ------------------------------- */

    const searchButton = document.querySelector(".search-btn");

    searchButton.addEventListener("mouseenter", () => {

        searchButton.style.boxShadow =
            "0 30px 70px rgba(140,120,255,.22)";

    });

    searchButton.addEventListener("mouseleave", () => {

        searchButton.style.boxShadow =
            "0 18px 40px rgba(120,105,190,.12)";

    });

});