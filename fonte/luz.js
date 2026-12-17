const format = value => value.toLocaleString('pt-BR', {maximumFractionDigits: 1});

export function traceLight(config) {
  const {led, low, lowerFine, high, dia, focal, focalThird, lens3, aperture, darkfield} = config;
  const source = led + 7.62;
  const sample = 291.25;
  const planes = [
    {z: led + 3.645, radius: 12.47, focal, name: 'Lente junto ao LED'},
    {z: led + .5, radius: 11, name: 'Abertura do suporte'},
    {z: low + lowerFine + 5.145, radius: 12.47, focal, name: 'Lente inferior'},
  ];
  if (lens3) planes.push({z: high + 5.145, radius: 12.47, focal: focalThird, name: 'Terceira lente'});
  if (aperture) planes.push({
    z: dia - (darkfield ? .85 : .55), radius: aperture / 2,
    innerRadius: darkfield ? 3.5 : 0, name: darkfield ? 'Máscara de campo escuro' : 'Diafragma'
  });
  const invalid = planes.some(plane => plane.z >= source || plane.z <= sample);
  const stack = planes.filter(plane => plane.z < source && plane.z > sample)
    .sort((a, b) => b.z - a.z);
  stack.push({z: sample, radius: Infinity, name: 'Amostra'});

  function ray(origin, slope) {
    let x = origin;
    let z = source;
    const points = [[x, z]];
    for (const plane of stack) {
      x += slope * (z - plane.z);
      z = plane.z;
      points.push([x, z]);
      if (Math.abs(x) > plane.radius || Math.abs(x) < (plane.innerRadius ?? 0)) return {points, reached: false};
      if (plane.focal) slope -= x / plane.focal;
    }
    return {points, reached: true};
  }

  const paths = [];
  const hits = [];
  for (let emitter = -4; emitter <= 4; emitter++) {
    for (let angle = -60; angle <= 60; angle++) {
      const result = ray(emitter * .5, angle / 80);
      if (result.reached) hits.push(result.points.at(-1)[0]);
      if (emitter % 4 === 0 && angle % 10 === 0) paths.push(result);
    }
  }
  return {source, sample, planes: stack, paths, invalid,
    diameter: hits.length ? Math.max(...hits) - Math.min(...hits) : null};
}

export function drawLight(canvas, config) {
  const {source, sample, planes, paths, invalid, diameter} = traceLight(config);
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  const pixelRatio = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = width * pixelRatio;
  canvas.height = height * pixelRatio;
  const ctx = canvas.getContext('2d');
  ctx.scale(pixelRatio, pixelRatio);
  const top = document.querySelector('.toolbar').offsetHeight + 34;
  const bottom = height - 58;
  const center = width * .44;
  const extent = Math.max(20, ...paths.flatMap(path => path.points.map(([x]) => Math.abs(x))));
  const sx = width * .32 / extent;
  const sy = (bottom - top) / (source - sample);
  const y = z => top + (source - z) * sy;
  const line = (x1, y1, x2, y2, color, weight = 1) => {
    ctx.beginPath();
    ctx.strokeStyle = color;
    ctx.lineWidth = weight;
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
  };
  ctx.font = '12px system-ui, sans-serif';
  ctx.textBaseline = 'middle';
  for (let z = Math.ceil(sample / 10) * 10; z < source; z += 10) {
    line(55, y(z), width - 18, y(z), '#2c3e40');
    ctx.fillStyle = '#a9b5b7';
    ctx.fillText(z + ' mm', 10, y(z));
  }
  line(center, top, center, bottom, '#607f82');
  for (const {points, reached} of paths) {
    for (let i = 1; i < points.length; i++) {
      const [x0, z0] = points[i-1];
      const [x1, z1] = points[i];
      line(center + x0 * sx, y(z0), center + x1 * sx, y(z1),
        reached ? '#fbd378a8' : '#c48f4480');
    }
    if (!reached) {
      const [x, z] = points.at(-1);
      const px = center + x*sx;
      line(px-2, y(z)-2, px+2, y(z)+2, '#ec825f');
      line(px+2, y(z)-2, px-2, y(z)+2, '#ec825f');
    }
  }
  const compact = width < 550;
  const labels = [{name: 'LED', z: source}];
  line(center - 2*sx, top, center + 2*sx, top, '#ffe283', 4);
  for (const {name, z, radius, focal, innerRadius} of planes) {
    const row = y(z);
    if (focal) {
      line(center - radius*sx, row, center + radius*sx, row, '#99d9c8', 3);
    } else if (Number.isFinite(radius)) {
      line(center - 19*sx, row, center - radius*sx, row, '#adbfc0', 3);
      line(center + radius*sx, row, center + 19*sx, row, '#adbfc0', 3);
      if (innerRadius) line(center - innerRadius*sx, row, center + innerRadius*sx, row, '#adbfc0', 3);
    } else {
      line(55, row, width - 18, row, '#d6e0e0', 2);
    }
    if (name !== 'Abertura do suporte') labels.push({name, z});
  }
  let labelY = top - 19;
  const labelX = width * (compact ? .63 : .73);
  for (const {name, z} of labels) {
    labelY = Math.max(y(z), labelY + 19);
    line(labelX - 20, y(z), labelX - 6, labelY, '#607f82');
    const label = compact && name === 'Lente junto ao LED' ? 'Lente do LED' : name;
    ctx.fillStyle = '#172326';
    ctx.fillRect(labelX - 3, labelY - 8, ctx.measureText(label).width + 6, 16);
    ctx.fillStyle = '#f2f4ef';
    ctx.fillText(label, labelX, labelY);
  }
  if (diameter !== null) {
    const left = center - diameter * sx / 2;
    const right = center + diameter * sx / 2;
    line(left, bottom, right, bottom, '#fbd378', 3);
  }
  line(center, bottom+23, center+10*sx, bottom+23, '#99d9c8', 2);
  ctx.fillStyle = '#a9b5b7';
  ctx.fillText('10 mm', center, bottom+35);

  if (invalid) return 'Há um elemento fora do trajeto entre o LED e a amostra.';
  if (diameter === null) return 'Nenhum raio do modelo alcança a amostra.';
  const lenses = planes.filter(plane => plane.focal);
  const gaps = lenses.slice(1).map((plane, index) => format(lenses[index].z - plane.z));
  return `Feixe na amostra ≈ Ø${format(diameter)} mm · Emissor à amostra ${format(source - sample)} mm · Entre centros das lentes ${gaps.join(' / ')} mm.`;
}
