---
layout: page
title: fun
permalink: /fun/
description: Films, games, climbing, and everything else.
nav: true
nav_order: 4
---

<!--
  Recently watched: generated from my Letterboxd RSS feed at build time by bin/fetch_letterboxd.py
  (the site rebuilds daily). Concert diary: entries in _data/concerts.yml, photos in assets/img/fun/.
-->

## Recently watched

{% assign films = site.data.letterboxd %}
{% if films and films.size > 0 %}

<div class="lb-grid">
  {% for film in films limit: 8 %}
    <a class="lb-film" href="{{ film.link }}" title="{{ film.title | escape }} ({{ film.year }})">
      {% if film.poster %}<img src="{{ film.poster }}" alt="Poster for {{ film.title | escape }}" loading="lazy">{% endif %}
      <div class="lb-meta">
        <div class="lb-title">{{ film.title }} <span class="lb-year">{{ film.year }}</span></div>
        <div class="lb-rating">
          <span class="lb-stars">{{ film.stars }}</span>
          {% if film.liked %}<span class="lb-like" title="Liked">♥</span>{% endif %}
          {% if film.rewatch %}<span class="lb-rewatch" title="Rewatch">↻</span>{% endif %}
        </div>
        {% if film.review != '' and film.spoilers == false %}
          <div class="lb-review">“{{ film.review | truncate: 110 }}”</div>
        {% elsif film.spoilers %}
          <div class="lb-review lb-spoiler">Review contains spoilers</div>
        {% endif %}
      </div>
    </a>
  {% endfor %}
</div>

<p class="lb-more">More on <a href="https://letterboxd.com/niiharder/">Letterboxd</a>.</p>
{% else %}
I log everything I watch on <a href="https://letterboxd.com/niiharder/">Letterboxd</a>.
{% endif %}

## Puzzles

I really enjoy solving puzzles. One of my favorite activities is [Puzzled Pint](https://puzzledpint.org/), where you meet up on the second Tuesday of the month to solve themed puzzles at a local bar. I also enjoy puzzle hunts, and have attempted a few with my friends [Quin](https://qabarr.com/) and [Molly](https://mollywolfson.github.io/), and with my sister [Roohi](https://roohidalal.github.io/)!

## Concert diary

{% assign concerts = site.data.concerts | default: "" %}
{% if concerts != "" and concerts.size > 0 %}
{% assign dated = concerts | where_exp: "c", "c.date" | sort: "date" | reverse %}
{% assign undated = concerts | where_exp: "c", "c.date == nil" %}
{% assign by_year = dated | group_by_exp: "c", "c.date | date: '%Y-%m-%d' | slice: 0, 4" %}

{% for group in by_year %}
<h3 class="gig-year">{{ group.name }}</h3>
<div class="gig-grid">
  {% for c in group.items %}{% include gig_card.liquid gig=c %}{% endfor %}
</div>
{% endfor %}

{% if undated.size > 0 %}
<h3 class="gig-year">{% if dated.size > 0 %}Date TBD{% endif %}</h3>
<div class="gig-grid">
  {% for c in undated %}{% include gig_card.liquid gig=c %}{% endfor %}
</div>
{% endif %}
{% endif %}

<style>
  .lb-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 1.25rem;
    margin: 1rem 0;
  }
  .lb-film {
    display: block;
    color: inherit;
    text-decoration: none !important;
  }
  .lb-film img {
    width: 100%;
    aspect-ratio: 2 / 3;
    object-fit: cover;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
    transition: transform 0.15s ease;
  }
  .lb-film:hover img {
    transform: translateY(-3px);
  }
  .lb-meta {
    margin-top: 0.4rem;
    font-size: 0.85rem;
    line-height: 1.3;
  }
  .lb-title {
    font-weight: 600;
  }
  .lb-year,
  .lb-review {
    color: var(--global-text-color-light);
  }
  .lb-stars {
    color: #00c030; /* Letterboxd green */
    letter-spacing: 1px;
  }
  .lb-like {
    color: #ff8000; /* Letterboxd orange */
    margin-left: 0.25rem;
  }
  .lb-rewatch {
    color: #40bcf4; /* Letterboxd blue */
    margin-left: 0.25rem;
  }
  .lb-review {
    font-style: italic;
    margin-top: 0.2rem;
  }
  .lb-more {
    font-size: 0.9rem;
  }
  .gig-year {
    margin-top: 1.5rem;
  }
  .gig-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
    gap: 1.25rem;
    margin: 0.75rem 0 1.5rem;
  }
  .gig img {
    width: 100%;
    aspect-ratio: 4 / 5;
    object-fit: cover;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
    cursor: zoom-in;
  }
  .gig-meta {
    margin-top: 0.45rem;
    font-size: 0.85rem;
    line-height: 1.35;
  }
  .gig-artist {
    font-weight: 600;
    font-size: 0.95rem;
  }
  .gig-spotify {
    color: #1db954 !important; /* Spotify green */
    margin-left: 0.3rem;
  }
  .gig-where,
  .gig-date,
  .gig-note {
    color: var(--global-text-color-light);
  }
  .gig-note {
    font-style: italic;
  }
</style>
