<p align="center">
  <img src="./assets/img/nox-terminal-header.svg" width="100%" alt="MNL-NOX — Systems, Software and Security" />
</p>

<p align="center">
  <a href="https://mnl-nox.github.io/mnl-nox/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/manoel-e-s-s-042691426/">LinkedIn</a> ·
  <a href="mailto:ghostnether82@gmail.com">Email</a> ·
  <a href="https://github.com/mnl-nox">GitHub</a>
</p>

<p align="center">
  <strong>Systems Engineering · Software Architecture · Security Research · Product Thinking</strong>
</p>

<p align="center">
  <sub>Independent learner and early-career developer building a foundation in systems and software engineering.</sub>
</p>

<p align="center">
  <a href="#english">English</a> · <a href="#português">Português</a>
</p>

---

<a id="english"></a>
## EN / Engineering from first principles

I'm Manoel, an Information Systems and Systems Analysis & Development student and an early-career developer. My work sits at the intersection of low-level programming, Linux, software architecture, security-minded engineering and practical product development.

I am interested in understanding software across its full execution path: from data structures, memory and system calls to processes, filesystems, networks and user-facing applications. I use that understanding to build small, inspectable systems, investigate failure modes and improve implementation quality.

My longer-term direction is hybrid: **deep technical engineering combined with research, product judgment and technology strategy**. This describes the direction of my development—not a claim of executive tenure or senior-level professional experience.

### Engineering principles

- **First principles:** understand the mechanisms behind abstractions, not only how to call an API.
- **Evidence over assumption:** reproduce issues, inspect behavior, collect diagnostic data and validate fixes.
- **Explicit trade-offs:** document constraints, design decisions, risks and known limitations.
- **Build and verify:** prefer working implementations, automated tests and reproducible environments.
- **Security by design:** consider trust boundaries, input handling, permissions and failure modes early.
- **Continuous learning:** use projects as laboratories and document what the implementation actually demonstrates.

### Focus areas

| Area | Current direction |
| --- | --- |
| Systems engineering | C, POSIX interfaces, processes, memory, filesystems and Linux |
| Software architecture | Modular design, interfaces, maintainability and technical documentation |
| Security research | Secure development, system diagnostics and authorized laboratory testing |
| Product engineering | Practical application design, APIs, data management and deployment |
| Engineering operations | Git, automated checks, reproducible environments and troubleshooting |

## Selected engineering work

The projects below are selected because they expose different engineering concerns. Descriptions reflect their documented scope; consult each repository for current implementation details, build instructions and limitations.

### [CPU Reader](https://github.com/mnl-nox/cpu-reader)
**C99 · Linux · System observability**

A Linux observability library and toolkit focused on CPU metrics, system telemetry and process inspection. The project includes terminal and GTK4 monitoring interfaces, diagnostic reports, tests, sanitizer workflows and Debian packaging. Public telemetry and process APIs are documented as beta.

- Engineering themes: operating-system interfaces, data collection, observability and API design.
- Validation: automated tests and sanitizer-oriented workflows.
- [CI](https://github.com/mnl-nox/cpu-reader/actions/workflows/ci.yml) · [Documentation](https://github.com/mnl-nox/cpu-reader/blob/main/doc/README.md) · [Security](https://github.com/mnl-nox/cpu-reader/blob/main/SECURITY.md)

### [File Manager](https://github.com/mnl-nox/file-manager)
**C11 · POSIX · Linux filesystem**

A terminal file manager used to explore filesystem APIs, command parsing, resource ownership and application boundaries. Its documented design includes a replaceable filesystem port, a POSIX adapter and automated tests. It is **not** a filesystem sandbox; its security documentation should be consulted before use in sensitive environments.

- Engineering themes: filesystem operations, abstraction boundaries and resource lifecycle.
- [CI](https://github.com/mnl-nox/file-manager/actions/workflows/ci.yml) · [Documentation](https://github.com/mnl-nox/file-manager/blob/main/doc/README.md) · [Security](https://github.com/mnl-nox/file-manager/blob/main/SECURITY.md)

### [simpleBash / Nox Shell](https://github.com/mnl-nox/simpleBash)
**C11 · Shell implementation · Linux**

A small command interpreter written in C to study shell fundamentals, parsing, built-ins, environment variables and process-oriented programming. The project documentation describes 12 built-in commands.

- Engineering themes: command interpretation, process interaction and systems programming.
- [Project documentation](https://github.com/mnl-nox/simpleBash/blob/main/doc/README.md)

### [Product Manager](https://github.com/mnl-nox/product_manager)
**Python · Web · Desktop/PWA · Docker · SQLite**

An operational management application covering products, customers, inventory, purchasing, sales, finance and data export. The documented scope includes a web interface, desktop/PWA distribution, role-based access control, a JSON API and Docker Compose deployment with persistent storage.

- Engineering themes: application architecture, data modeling, access control and deployment.
- [Releases](https://github.com/mnl-nox/product_manager/releases) · [Wiki](https://github.com/mnl-nox/product_manager/wiki) · [Security](https://github.com/mnl-nox/product_manager/blob/main/SECURITY.md)

[Explore all repositories →](https://github.com/mnl-nox?tab=repositories)

## Technical toolkit

The lists below distinguish the areas I actively use or focus on from technologies I am exploring. They are not certifications, and they do not imply equal proficiency across every tool.

**Hands-on focus / current study**

- **Languages:** C, Python, Bash and JavaScript.
- **Systems:** Linux, Debian, POSIX, shell environments and filesystem tooling.
- **Build and debugging:** GCC, Clang, GNU Make, CMake, GDB, sanitizers and Valgrind.
- **Engineering workflow:** Git, GitHub, documentation, tests and CI workflows.
- **Application and data:** HTML, CSS, SQLite, Docker and GTK.

**Additional areas under exploration**

- C++, C#, Rust, Go, Java and Assembly.
- Networking fundamentals: TCP/IP, DNS, DHCP, HTTP(S), SSH, IPv4/IPv6, VLANs and VPN concepts.
- Diagnostics and security tooling: Wireshark, tcpdump, Nmap, Netcat, Ghidra, Burp Suite and OWASP ZAP.
- Virtualization and infrastructure: QEMU, KVM, VirtualBox, VMware, containers and Nginx.

Tools are used according to project needs. Listing a tool here does not mean that every listed technology is used in every repository.

## How I approach engineering work

1. **Frame the problem:** identify the user need, system boundary, constraints and failure conditions.
2. **Inspect the environment:** examine dependencies, interfaces, runtime behavior and available evidence.
3. **Design the smallest useful solution:** define responsibilities, data flow and error handling before adding complexity.
4. **Implement incrementally:** keep changes reviewable and preserve existing behavior where required.
5. **Verify:** run relevant tests, diagnostics and static or dynamic checks; record what was and was not tested.
6. **Document:** explain setup, usage, architecture, limitations and security considerations.
7. **Iterate:** use findings from validation to prioritize the next engineering improvement.

## Security and responsible research

Security is part of engineering quality, not a decorative label. My security-related learning and testing are restricted to systems I own, controlled laboratories, intentionally vulnerable environments and targets for which explicit authorization has been granted.

I aim to understand defensive concepts such as attack surface, trust boundaries, least privilege, input validation, dependency risk, secure configuration, logging and incident diagnosis. I do not present tool familiarity as proof of professional penetration-testing experience.

## Documentation and repository structure

This repository also contains the portfolio website and supporting material. The website is a separate static project; this README is the technical profile and project index.

- `docs/` — architecture, security and analytics documentation.
- `scripts/` — site validation and reporting utilities.
- `assets/` — visual assets and website resources.
- `.github/workflows/` — repository automation and Pages workflow.

For implementation-specific claims, the linked project repositories and their documentation are the source of truth.

## GitHub activity

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=mnl-nox&layout=compact&langs_count=8&size_weight=0.5&count_weight=0.5&theme=transparent&hide_border=true&title_color=00C9A7&text_color=c9d1d9" alt="Most used languages in public repositories" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=mnl-nox&show_icons=true&hide_border=true&theme=transparent&title_color=00C9A7&icon_color=00C9A7&text_color=c9d1d9&include_all_commits=true" alt="GitHub profile statistics" />
</p>

<sub>These metrics are generated by third-party services and may be delayed or unavailable. Repository language distribution is not a measure of proficiency.</sub>

## Connect

I welcome thoughtful technical discussions, open-source collaboration, code review and opportunities to contribute to useful software—especially in systems, Linux, developer tooling and software engineering.

- [GitHub](https://github.com/mnl-nox)
- [LinkedIn](https://www.linkedin.com/in/manoel-e-s-s-042691426/)
- [Email](mailto:ghostnether82@gmail.com)
- [Portfolio website](https://mnl-nox.github.io/mnl-nox/)

---

<a id="português"></a>
## PT / Engenharia a partir dos fundamentos

Sou Manoel, estudante de Sistemas de Informação e Análise e Desenvolvimento de Sistemas, e desenvolvedor em início de carreira. Meu trabalho se concentra na interseção entre programação de baixo nível, Linux, arquitetura de software, engenharia orientada à segurança e desenvolvimento de produtos práticos.

Tenho interesse em compreender o caminho completo de execução do software: estruturas de dados, memória e chamadas de sistema até processos, sistemas de arquivos, redes e aplicações. Uso esse conhecimento para construir sistemas pequenos e inspecionáveis, investigar modos de falha e melhorar a qualidade das implementações.

Minha direção de longo prazo é híbrida: **engenharia técnica aprofundada combinada com pesquisa, visão de produto e estratégia tecnológica**. Isso representa uma direção de desenvolvimento profissional — não uma alegação de experiência executiva ou senioridade profissional.

### Princípios de engenharia

- **Primeiros princípios:** compreender os mecanismos por trás das abstrações, não apenas utilizar APIs.
- **Evidência antes de suposição:** reproduzir problemas, inspecionar comportamentos, coletar dados e validar correções.
- **Trade-offs explícitos:** documentar restrições, decisões de projeto, riscos e limitações conhecidas.
- **Construir e verificar:** priorizar implementações funcionais, testes automatizados e ambientes reproduzíveis.
- **Segurança desde o projeto:** considerar limites de confiança, entradas, permissões e modos de falha desde o início.
- **Aprendizado contínuo:** utilizar projetos como laboratórios e documentar o que cada implementação realmente demonstra.

### Áreas de foco

| Área | Direção atual |
| --- | --- |
| Engenharia de sistemas | C, interfaces POSIX, processos, memória, sistemas de arquivos e Linux |
| Arquitetura de software | Design modular, interfaces, manutenibilidade e documentação técnica |
| Pesquisa em segurança | Desenvolvimento seguro, diagnóstico de sistemas e testes em laboratórios autorizados |
| Engenharia de produto | Aplicações práticas, APIs, gerenciamento de dados e implantação |
| Operações de engenharia | Git, verificações automatizadas, ambientes reproduzíveis e troubleshooting |

## Projetos de engenharia em destaque

Os projetos abaixo foram selecionados por abordarem diferentes problemas de engenharia. As descrições refletem o escopo documentado; consulte cada repositório para obter instruções atuais de compilação, execução e limitações.

### [CPU Reader](https://github.com/mnl-nox/cpu-reader)
**C99 · Linux · Observabilidade de sistemas**

Biblioteca e conjunto de ferramentas de observabilidade local para Linux, com foco em métricas de CPU, telemetria do sistema e inspeção de processos. O projeto inclui interfaces de monitoramento em terminal e GTK4, relatórios de diagnóstico, testes, fluxos com sanitizers e empacotamento Debian. As APIs públicas de telemetria e processos estão documentadas como beta.

- Temas de engenharia: interfaces do sistema operacional, coleta de dados, observabilidade e design de APIs.
- Validação: testes automatizados e fluxos orientados a sanitizers.
- [CI](https://github.com/mnl-nox/cpu-reader/actions/workflows/ci.yml) · [Documentação](https://github.com/mnl-nox/cpu-reader/blob/main/doc/README.md) · [Segurança](https://github.com/mnl-nox/cpu-reader/blob/main/SECURITY.md)

### [File Manager](https://github.com/mnl-nox/file-manager)
**C11 · POSIX · Sistema de arquivos Linux**

Gerenciador de arquivos em terminal desenvolvido para explorar APIs de filesystem, parsing de comandos, propriedade de recursos e limites da aplicação. O design documentado inclui uma interface substituível para o filesystem, um adaptador POSIX e testes automatizados. **Não é um sandbox de sistema de arquivos**; consulte a documentação de segurança antes de utilizá-lo em ambientes sensíveis.

- Temas de engenharia: operações de filesystem, limites de abstração e ciclo de vida de recursos.
- [CI](https://github.com/mnl-nox/file-manager/actions/workflows/ci.yml) · [Documentação](https://github.com/mnl-nox/file-manager/blob/main/doc/README.md) · [Segurança](https://github.com/mnl-nox/file-manager/blob/main/SECURITY.md)

### [simpleBash / Nox Shell](https://github.com/mnl-nox/simpleBash)
**C11 · Implementação de shell · Linux**

Interpretador de comandos compacto, escrito em C, para estudar fundamentos de shell, parsing, comandos internos, variáveis de ambiente e programação orientada a processos. A documentação do projeto descreve 12 comandos internos.

- Temas de engenharia: interpretação de comandos, interação com processos e programação de sistemas.
- [Documentação do projeto](https://github.com/mnl-nox/simpleBash/blob/main/doc/README.md)

### [Product Manager](https://github.com/mnl-nox/product_manager)
**Python · Web · Desktop/PWA · Docker · SQLite**

Aplicação de gestão operacional que abrange produtos, clientes, estoque, compras, vendas, finanças e exportação de dados. O escopo documentado inclui interface web, distribuição desktop/PWA, controle de acesso baseado em papéis, API JSON e implantação com Docker Compose e armazenamento persistente.

- Temas de engenharia: arquitetura de aplicações, modelagem de dados, controle de acesso e implantação.
- [Releases](https://github.com/mnl-nox/product_manager/releases) · [Wiki](https://github.com/mnl-nox/product_manager/wiki) · [Segurança](https://github.com/mnl-nox/product_manager/blob/main/SECURITY.md)

[Explorar todos os repositórios →](https://github.com/mnl-nox?tab=repositories)

## Ferramentas e tecnologias

As listas distinguem as áreas de uso e foco atual das tecnologias em exploração. Elas não representam certificações nem indicam proficiência equivalente em todas as ferramentas.

**Foco prático / estudo atual**

- **Linguagens:** C, Python, Bash e JavaScript.
- **Sistemas:** Linux, Debian, POSIX, ambientes shell e ferramentas de filesystem.
- **Build e depuração:** GCC, Clang, GNU Make, CMake, GDB, sanitizers e Valgrind.
- **Fluxo de engenharia:** Git, GitHub, documentação, testes e CI.
- **Aplicações e dados:** HTML, CSS, SQLite, Docker e GTK.

**Outras áreas em exploração**

- C++, C#, Rust, Go, Java e Assembly.
- Fundamentos de redes: TCP/IP, DNS, DHCP, HTTP(S), SSH, IPv4/IPv6, VLANs e conceitos de VPN.
- Diagnóstico e segurança: Wireshark, tcpdump, Nmap, Netcat, Ghidra, Burp Suite e OWASP ZAP.
- Virtualização e infraestrutura: QEMU, KVM, VirtualBox, VMware, containers e Nginx.

As ferramentas são utilizadas conforme a necessidade de cada projeto. A presença de uma tecnologia nesta lista não significa que ela seja utilizada em todos os repositórios.

## Como conduzo o trabalho de engenharia

1. **Definir o problema:** identificar a necessidade, os limites do sistema, as restrições e as condições de falha.
2. **Inspecionar o ambiente:** examinar dependências, interfaces, comportamento em execução e evidências disponíveis.
3. **Projetar a menor solução útil:** definir responsabilidades, fluxo de dados e tratamento de erros antes de adicionar complexidade.
4. **Implementar incrementalmente:** manter mudanças revisáveis e preservar o comportamento existente quando necessário.
5. **Verificar:** executar testes, diagnósticos e verificações estáticas ou dinâmicas; registrar o que foi e o que não foi testado.
6. **Documentar:** explicar instalação, uso, arquitetura, limitações e considerações de segurança.
7. **Iterar:** utilizar os resultados da validação para priorizar a próxima melhoria.

## Segurança e pesquisa responsável

Segurança faz parte da qualidade de engenharia; não é um rótulo decorativo. Meus estudos e testes relacionados à segurança são restritos a sistemas próprios, laboratórios controlados, ambientes intencionalmente vulneráveis e alvos para os quais exista autorização explícita.

Busco compreender conceitos defensivos como superfície de ataque, limites de confiança, privilégio mínimo, validação de entradas, riscos de dependências, configuração segura, logging e diagnóstico de incidentes. Familiaridade com ferramentas não é apresentada como prova de experiência profissional em pentest.

## Documentação e estrutura do repositório

Este repositório também contém o site do portfólio e materiais de apoio. O site é um projeto estático separado; este README funciona como perfil técnico e índice dos projetos.

- `docs/` — documentação de arquitetura, segurança e analytics.
- `scripts/` — utilitários de validação e relatórios do site.
- `assets/` — recursos visuais e arquivos do website.
- `.github/workflows/` — automações do repositório e workflow do Pages.

Para afirmações específicas sobre implementação, os repositórios dos projetos e suas documentações são a fonte de referência.

## Atividade no GitHub

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=mnl-nox&layout=compact&langs_count=8&size_weight=0.5&count_weight=0.5&theme=transparent&hide_border=true&title_color=00C9A7&text_color=c9d1d9" alt="Linguagens mais utilizadas nos repositórios públicos" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=mnl-nox&show_icons=true&hide_border=true&theme=transparent&title_color=00C9A7&icon_color=00C9A7&text_color=c9d1d9&include_all_commits=true" alt="Estatísticas do perfil GitHub" />
</p>

<sub>Estas métricas são geradas por serviços externos e podem apresentar atrasos ou indisponibilidade. A distribuição de linguagens dos repositórios não mede proficiência.</sub>

## Contato

Tenho interesse em discussões técnicas consistentes, colaboração open source, revisão de código e oportunidades para contribuir com software útil — especialmente em sistemas, Linux, ferramentas para desenvolvedores e engenharia de software.

- [GitHub](https://github.com/mnl-nox)
- [LinkedIn](https://www.linkedin.com/in/manoel-e-s-s-042691426/)
- [E-mail](mailto:ghostnether82@gmail.com)
- [Site do portfólio](https://mnl-nox.github.io/mnl-nox/)

<p align="center">
  <img src="./assets/img/nox-terminal-footer.svg" width="100%" alt="MNL-NOX — build, break, learn, improve" />
</p>
